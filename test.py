import file, command, builder, commands.commands_lines

new_file = file.file("hi.cp")

new_class = commands.commands_lines.class_new("Yuval", ["private"])
new_builder = builder.builder()
new_builder.add_command(commands.commands_lines.declare_var("int","hi",12, ["private"]))

new_class.builder = new_builder

new_file.add_command(new_class)

print(new_file.build())