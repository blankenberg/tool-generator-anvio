from tool_generator_anvio.parameters import ParameterBoolean, ParameterFASTA, ParameterINT


def test_integer_parameter_renders_xml_and_optional_command():
    parameter = ParameterINT(
        "num-samples",
        "-n",
        "--num-samples",
        {"default": 3, "help": "Number of samples."},
    )

    assert parameter.name == "num_samples"
    assert 'type="integer"' in parameter.to_xml_param()
    assert 'value="3"' in parameter.to_xml_param()
    assert "--num-samples '${num_samples}'" in parameter.to_cmd_line()
    assert "#if $str($num_samples):" in parameter.to_cmd_line()


def test_required_fasta_parameter_renders_data_input():
    parameter = ParameterFASTA(
        "input-fasta",
        "",
        "--input-fasta",
        {"required": True, "help": "Input FASTA."},
    )

    xml = parameter.to_xml_param()

    assert 'type="data"' in xml
    assert 'format="fasta"' in xml
    assert 'optional="False"' in xml
    assert "--input-fasta '${input_fasta}'" in parameter.to_cmd_line()


def test_boolean_parameter_uses_truevalue_and_falsevalue():
    parameter = ParameterBoolean(
        "verbose",
        "-v",
        "--verbose",
        {"default": False, "help": "Print more output.", "action": "store_true"},
    )

    xml = parameter.to_xml_param()

    assert 'type="boolean"' in xml
    assert 'truevalue="--verbose"' in xml
    assert 'falsevalue=""' in xml
    assert parameter.to_cmd_line() == "${verbose}\n"
