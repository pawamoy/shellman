# shellman

shellman package.

Write documentation in comments and render it with templates. Read documentation from shell script comments and render it with templates.

shellman reads specified FILEs and searches for special comments beginning with two sharps (\#\#). It extracts documentation from these comment lines, and then generate a document by rendering a template. The template rendering is done with Jinja2. See [https://jinja.palletsprojects.com/en/3.1.x/](<https://jinja.palletsprojects.com/en/3.1.x/>). Write documentation in comments and render it with templates.

Modules:

- **`cli`** –

  Deprecated. Import directly from `shellman` instead.
- **`context`** –

  Deprecated. Import directly from `shellman` instead.
- **`reader`** –

  Deprecated. Import directly from `shellman` instead.
- **`tags`** –

  Deprecated. Import directly from `shellman` instead.
- **`templates`** –

  Deprecated. Import directly from `shellman` instead.

Classes:

- **`AliasTag`** –

  A tag representing a shell alias.
- **`AuthorTag`** –

  A tag representing an author.
- **`BriefTag`** –

  A tag representing a summary.
- **`BugTag`** –

  A tag representing a bug note.
- **`CaveatTag`** –

  A tag representing caveats.
- **`CopyrightTag`** –

  A tag representing copyright information.
- **`DateTag`** –

  A tag representing a date.
- **`DescTag`** –

  A tag representing a description.
- **`DocBlock`** –

  A documentation block.
- **`DocFile`** –

  A shell script or documentation file.
- **`DocLine`** –

  A documentation line.
- **`DocStream`** –

  A stream of shell code or documentation.
- **`DocType`** –

  Enumeration of the possible types of documentation.
- **`EnvTag`** –

  A tag representing an environment variable used by the script.
- **`ErrorTag`** –

  A tag representing a known error.
- **`ExampleTag`** –

  A tag representing a code/shell example.
- **`ExitTag`** –

  A tag representing an exit code.
- **`FileTag`** –

  A tag representing a file used by a script.
- **`FunctionTag`** –

  A tag representing a shell function.
- **`HistoryTag`** –

  A tag representing a script's history.
- **`LicenseTag`** –

  A tag representing a license.
- **`NoteTag`** –

  A tag representing a note.
- **`OptionTag`** –

  A tag representing a command-line option.
- **`PromptTag`** –

  A tag representing a shell prompt.
- **`SeealsoTag`** –

  A tag representing "See Also" information.
- **`StderrTag`** –

  A tag representing the standard error of a script/function.
- **`StdinTag`** –

  A tag representing the standard input of a script/function.
- **`StdoutTag`** –

  A tag representing the standard output of a script/function.
- **`Tag`** –

  Base class for tags.
- **`Template`** –

  Shellman templates.
- **`TextTag`** –

  A simple tag holding text only.
- **`TrapTag`** –

  A tag representing a shell trap.
- **`UsageTag`** –

  A tag representing the command-line usage of a script.
- **`ValueDescTag`** –

  A tag holding a value and a description.
- **`VersionTag`** –

  A tag representing a version.

Functions:

- **`console_width`** –

  Return current console width.
- **`do_body`** –

  Get the body of a text.
- **`do_escape`** –

  Escape (HTML) given text.
- **`do_firstline`** –

  Get the first line of a text.
- **`do_firstword`** –

  Get the first word of a string.
- **`do_format`** –

  Override Jinja's format filter to use format method instead of % operator.
- **`do_groffauto`** –

  Convert a string to the Groff format.
- **`do_groffautoemphasis`** –

  Automatically mark uppercase words as Groff emphasis.
- **`do_groffautoescape`** –

  Automatically Groff-escape dashes, single/double quotes, dots and dollar signs in a string.
- **`do_groffautostrong`** –

  Automatically mark words starting with `-` or `--` as Groff strong.
- **`do_groffemphasis`** –

  Mark a string as Groff emphasis.
- **`do_groffstrong`** –

  Mark a string as Groff strong.
- **`do_groupby`** –

  Override Jinja's groupby filter to add un(sort) option.
- **`do_smartwrap`** –

  Smartly wrap the given text.
- **`get_parser`** –

  Return the CLI argument parser.
- **`main`** –

  Run the main program.

Attributes:

- **`DEFAULT_JSON_FILE`** –

  The default JSON file to read context from.
- **`ENV_VAR_PREFIX`** –

  The prefix for environment variables that will be used as context.
- **`FILTERS`** –

  The Jinja filters.
- **`TAGS`** (`dict[str | None, type[Tag]]`) –

  A dictionary of tag names and their corresponding tag classes.
- **`builtin_env`** –

  The built-in Jinja environment.
- **`helptext`** –

  Template for help text.
- **`manpage`** –

  Template for manpages.
- **`manpage_md`** –

  Template for manpages in Markdown format.
- **`tag_no_value_regex`** –

  Regex to match a tag without a value.
- **`tag_value_regex`** –

  Regex to match a tag and its value.
- **`usagetext`** –

  Template for usage text.
- **`wikipage`** –

  Template for wiki pages.

## DEFAULT\_JSON\_FILE

```
DEFAULT_JSON_FILE = '.shellman.json'
```

The default JSON file to read context from.

## ENV\_VAR\_PREFIX

```
ENV_VAR_PREFIX = 'SHELLMAN_CONTEXT_'
```

The prefix for environment variables that will be used as context.

## FILTERS

```
FILTERS = {
    "groffstrong": do_groffstrong,
    "groffemphasis": do_groffemphasis,
    "groffautostrong": do_groffautostrong,
    "groffautoemphasis": do_groffautoemphasis,
    "groffautoescape": do_groffautoescape,
    "groffauto": do_groffauto,
    "groupby": do_groupby,
    "firstword": do_firstword,
    "firstline": do_firstline,
    "body": do_body,
    "smartwrap": do_smartwrap,
    "format": do_format,
    "escape": do_escape,
}
```

The Jinja filters.

## TAGS

```
TAGS: dict[str | None, type[Tag]] = {
    None: TextTag,
    "alias": AliasTag,
    "author": AuthorTag,
    "bug": BugTag,
    "brief": BriefTag,
    "caveat": CaveatTag,
    "copyright": CopyrightTag,
    "date": DateTag,
    "desc": DescTag,
    "env": EnvTag,
    "error": ErrorTag,
    "example": ExampleTag,
    "exit": ExitTag,
    "file": FileTag,
    "function": FunctionTag,
    "history": HistoryTag,
    "license": LicenseTag,
    "note": NoteTag,
    "option": OptionTag,
    "prompt": PromptTag,
    "seealso": SeealsoTag,
    "stderr": StderrTag,
    "stdin": StdinTag,
    "stdout": StdoutTag,
    "trap": TrapTag,
    "usage": UsageTag,
    "version": VersionTag,
}
```

A dictionary of tag names and their corresponding tag classes.

## builtin\_env

```
builtin_env = _get_env(_get_builtin_path())
```

The built-in Jinja environment.

## helptext

```
helptext = Template(
    builtin_env,
    "helptext",
    context={"indent": 2, "option_padding": 22},
)
```

Template for help text.

## manpage

```
manpage = Template(
    builtin_env, "manpage.groff", context={"indent": 4}
)
```

Template for manpages.

## manpage\_md

```
manpage_md = Template(builtin_env, 'manpage.md')
```

Template for manpages in Markdown format.

## tag\_no\_value\_regex

```
tag_no_value_regex = re.compile(
    "^\\s*[\\\\@]([_a-zA-Z][\\w-]*)\\s*$"
)
```

Regex to match a tag without a value.

## tag\_value\_regex

```
tag_value_regex = re.compile(
    "^\\s*[\\\\@]([_a-zA-Z][\\w-]*)\\s+(.+)$"
)
```

Regex to match a tag and its value.

## usagetext

```
usagetext = Template(builtin_env, 'usagetext')
```

Template for usage text.

## wikipage

```
wikipage = Template(builtin_env, 'wikipage.md')
```

Template for wiki pages.

## AliasTag

```
AliasTag(name: str, description: str)
```

Bases: `ValueDescTag`

A tag representing a shell alias.

Methods:

- **`from_lines`** –

  Parse a value and its description from documentation lines.

Attributes:

- **`description`** (`str`) –

  The alias description.
- **`description_field_name`** (`str`) –

  The name of the field containing the description.
- **`name`** (`str`) –

  The alias name.
- **`tag`** (`str`) –

  The tag name used to identify aliases.
- **`value_field_name`** (`str`) –

  The name of the field containing the value.

### description

```
description: str
```

The alias description.

### description\_field\_name

```
description_field_name: str = 'description'
```

The name of the field containing the description.

### name

```
name: str
```

The alias name.

### tag

```
tag: str = 'alias'
```

The tag name used to identify aliases.

### value\_field\_name

```
value_field_name: str = 'name'
```

The name of the field containing the value.

### from\_lines

```
from_lines(lines: Sequence[DocLine]) -> Self
```

Parse a value and its description from documentation lines.

Parameters:

- #### **`lines`**

  (`Sequence[DocLine]`) –

  The documentation lines containing the value and description.

Returns:

- `Self` –

  A tag instance with the value and description stored in the configured fields.

## AuthorTag

```
AuthorTag(text: str)
```

Bases: `TextTag`

A tag representing an author.

Methods:

- **`from_lines`** –

  Join documentation line values into a text tag.

Attributes:

- **`text`** (`str`) –

  The tag's text.

### text

```
text: str
```

The tag's text.

### from\_lines

```
from_lines(lines: Sequence[DocLine]) -> TextTag
```

Join documentation line values into a text tag.

Parameters:

- #### **`lines`**

  (`Sequence[DocLine]`) –

  The documentation lines to parse.

Returns:

- `TextTag` –

  A tag instance with line values joined by newline characters.

## BriefTag

```
BriefTag(text: str)
```

Bases: `TextTag`

A tag representing a summary.

Methods:

- **`from_lines`** –

  Join documentation line values into a text tag.

Attributes:

- **`text`** (`str`) –

  The tag's text.

### text

```
text: str
```

The tag's text.

### from\_lines

```
from_lines(lines: Sequence[DocLine]) -> TextTag
```

Join documentation line values into a text tag.

Parameters:

- #### **`lines`**

  (`Sequence[DocLine]`) –

  The documentation lines to parse.

Returns:

- `TextTag` –

  A tag instance with line values joined by newline characters.

## BugTag

```
BugTag(text: str)
```

Bases: `TextTag`

A tag representing a bug note.

Methods:

- **`from_lines`** –

  Join documentation line values into a text tag.

Attributes:

- **`text`** (`str`) –

  The tag's text.

### text

```
text: str
```

The tag's text.

### from\_lines

```
from_lines(lines: Sequence[DocLine]) -> TextTag
```

Join documentation line values into a text tag.

Parameters:

- #### **`lines`**

  (`Sequence[DocLine]`) –

  The documentation lines to parse.

Returns:

- `TextTag` –

  A tag instance with line values joined by newline characters.

## CaveatTag

```
CaveatTag(text: str)
```

Bases: `TextTag`

A tag representing caveats.

Methods:

- **`from_lines`** –

  Join documentation line values into a text tag.

Attributes:

- **`text`** (`str`) –

  The tag's text.

### text

```
text: str
```

The tag's text.

### from\_lines

```
from_lines(lines: Sequence[DocLine]) -> TextTag
```

Join documentation line values into a text tag.

Parameters:

- #### **`lines`**

  (`Sequence[DocLine]`) –

  The documentation lines to parse.

Returns:

- `TextTag` –

  A tag instance with line values joined by newline characters.

## CopyrightTag

```
CopyrightTag(text: str)
```

Bases: `TextTag`

A tag representing copyright information.

Methods:

- **`from_lines`** –

  Join documentation line values into a text tag.

Attributes:

- **`text`** (`str`) –

  The tag's text.

### text

```
text: str
```

The tag's text.

### from\_lines

```
from_lines(lines: Sequence[DocLine]) -> TextTag
```

Join documentation line values into a text tag.

Parameters:

- #### **`lines`**

  (`Sequence[DocLine]`) –

  The documentation lines to parse.

Returns:

- `TextTag` –

  A tag instance with line values joined by newline characters.

## DateTag

```
DateTag(text: str)
```

Bases: `TextTag`

A tag representing a date.

Methods:

- **`from_lines`** –

  Join documentation line values into a text tag.

Attributes:

- **`text`** (`str`) –

  The tag's text.

### text

```
text: str
```

The tag's text.

### from\_lines

```
from_lines(lines: Sequence[DocLine]) -> TextTag
```

Join documentation line values into a text tag.

Parameters:

- #### **`lines`**

  (`Sequence[DocLine]`) –

  The documentation lines to parse.

Returns:

- `TextTag` –

  A tag instance with line values joined by newline characters.

## DescTag

```
DescTag(text: str)
```

Bases: `TextTag`

A tag representing a description.

Methods:

- **`from_lines`** –

  Join documentation line values into a text tag.

Attributes:

- **`text`** (`str`) –

  The tag's text.

### text

```
text: str
```

The tag's text.

### from\_lines

```
from_lines(lines: Sequence[DocLine]) -> TextTag
```

Join documentation line values into a text tag.

Parameters:

- #### **`lines`**

  (`Sequence[DocLine]`) –

  The documentation lines to parse.

Returns:

- `TextTag` –

  A tag instance with line values joined by newline characters.

## DocBlock

```
DocBlock(lines: list[DocLine] | None = None)
```

A documentation block.

Parameters:

- ### **`lines`**

  (`list[DocLine] | None`, default: `None` ) –

  The block's doc lines.

Methods:

- **`__bool__`** –

  True if the block has lines.
- **`append`** –

  Append a line to the block.

Attributes:

- **`doc_type`** (`str`) –

  The block type.
- **`first_line`** (`DocLine`) –

  The block's first doc line.
- **`lineno`** (`int`) –

  The block's first line number.
- **`lines`** –

  The block's doc lines.
- **`lines_number`** (`int`) –

  The number of lines in the block.
- **`path`** (`str`) –

  The block's origin file path.
- **`tag`** (`str`) –

  The block's tag.
- **`value`** (`str`) –

  The block's first line.
- **`values`** (`list[str]`) –

  The block's lines.

### doc\_type

```
doc_type: str
```

The block type.

### first\_line

```
first_line: DocLine
```

The block's first doc line.

### lineno

```
lineno: int
```

The block's first line number.

### lines

```
lines = lines if lines is not None else []
```

The block's doc lines.

### lines\_number

```
lines_number: int
```

The number of lines in the block.

### path

```
path: str
```

The block's origin file path.

### tag

```
tag: str
```

The block's tag.

### value

```
value: str
```

The block's first line.

### values

```
values: list[str]
```

The block's lines.

### \_\_bool\_\_

```
__bool__() -> bool
```

True if the block has lines.

### append

```
append(line: DocLine) -> None
```

Append a line to the block.

Parameters:

- #### **`line`**

  (`DocLine`) –

  The doc line to append.

## DocFile

```
DocFile(path: str)
```

A shell script or documentation file.

Parameters:

- ### **`path`**

  (`str`) –

  The path to the file.

Attributes:

- **`filename`** –

  The file name.
- **`filepath`** –

  The file path.
- **`sections`** (`dict[str, list[Tag]]`) –

  The documentation sections.

### filename

```
filename = Path(path).name
```

The file name.

### filepath

```
filepath = path
```

The file path.

### sections

```
sections: dict[str, list[Tag]] = _process_blocks(
    _preprocess_lines(_preprocess_stream(stream))
)
```

The documentation sections.

## DocLine

```
DocLine(
    path: str, lineno: int, tag: str | None, value: str
)
```

A documentation line.

Parameters:

- ### **`path`**

  (`str`) –

  The origin file path.
- ### **`lineno`**

  (`int`) –

  The line number in the file.
- ### **`tag`**

  (`str | None`) –

  The line's tag, if any.
- ### **`value`**

  (`str`) –

  The line's value.

Attributes:

- **`doc_type`** (`str`) –

  The line's doc type.
- **`lineno`** –

  The line number in the file.
- **`path`** –

  The origin file path.
- **`tag`** –

  The line's tag.
- **`value`** –

  The line's value.

### doc\_type

```
doc_type: str
```

The line's doc type.

### lineno

```
lineno = lineno
```

The line number in the file.

### path

```
path = path
```

The origin file path.

### tag

```
tag = tag or ''
```

The line's tag.

### value

```
value = value
```

The line's value.

## DocStream

```
DocStream(stream: Iterable[str], filename: str = '')
```

A stream of shell code or documentation.

Parameters:

- ### **`stream`**

  (`Iterable[str]`) –

  A text stream.
- ### **`filename`**

  (`str`, default: `''` ) –

  An optional file name.

Attributes:

- **`filename`** –

  The file name.
- **`filepath`** –

  The file path.
- **`sections`** –

  The documentation sections.

### filename

```
filename = filename
```

The file name.

### filepath

```
filepath = None
```

The file path.

### sections

```
sections = _process_blocks(
    _preprocess_lines(_preprocess_stream(stream))
)
```

The documentation sections.

## DocType

Enumeration of the possible types of documentation.

Attributes:

- **`INVALID`** –

  Invalid type.
- **`TAG`** –

  A tag.
- **`TAG_VALUE`** –

  A tag its value.
- **`VALUE`** –

  A value.

### INVALID

```
INVALID = 'I'
```

Invalid type.

### TAG

```
TAG = 'T'
```

A tag.

### TAG\_VALUE

```
TAG_VALUE = 'TV'
```

A tag its value.

### VALUE

```
VALUE = 'V'
```

A value.

## EnvTag

```
EnvTag(name: str, description: str)
```

Bases: `ValueDescTag`

A tag representing an environment variable used by the script.

Methods:

- **`from_lines`** –

  Parse a value and its description from documentation lines.

Attributes:

- **`description`** (`str`) –

  The environment variable description.
- **`description_field_name`** (`str`) –

  The name of the field containing the description.
- **`name`** (`str`) –

  The environment variable name.
- **`tag`** (`str`) –

  The tag name used to identify environment variables.
- **`value_field_name`** (`str`) –

  The name of the field containing the value.

### description

```
description: str
```

The environment variable description.

### description\_field\_name

```
description_field_name: str = 'description'
```

The name of the field containing the description.

### name

```
name: str
```

The environment variable name.

### tag

```
tag: str = 'env'
```

The tag name used to identify environment variables.

### value\_field\_name

```
value_field_name: str = 'name'
```

The name of the field containing the value.

### from\_lines

```
from_lines(lines: Sequence[DocLine]) -> Self
```

Parse a value and its description from documentation lines.

Parameters:

- #### **`lines`**

  (`Sequence[DocLine]`) –

  The documentation lines containing the value and description.

Returns:

- `Self` –

  A tag instance with the value and description stored in the configured fields.

## ErrorTag

```
ErrorTag(text: str)
```

Bases: `TextTag`

A tag representing a known error.

Methods:

- **`from_lines`** –

  Join documentation line values into a text tag.

Attributes:

- **`text`** (`str`) –

  The tag's text.

### text

```
text: str
```

The tag's text.

### from\_lines

```
from_lines(lines: Sequence[DocLine]) -> TextTag
```

Join documentation line values into a text tag.

Parameters:

- #### **`lines`**

  (`Sequence[DocLine]`) –

  The documentation lines to parse.

Returns:

- `TextTag` –

  A tag instance with line values joined by newline characters.

## ExampleTag

```
ExampleTag(
    brief: str, code: str, code_lang: str, description: str
)
```

Bases: `Tag`

A tag representing a code/shell example.

Methods:

- **`from_lines`** –

  Parse an example's summary, code, language, and description.

Attributes:

- **`brief`** (`str`) –

  The example's summary.
- **`code`** (`str`) –

  The example's code.
- **`code_lang`** (`str`) –

  The example's language.
- **`description`** (`str`) –

  The example's description.

### brief

```
brief: str
```

The example's summary.

### code

```
code: str
```

The example's code.

### code\_lang

```
code_lang: str
```

The example's language.

### description

```
description: str
```

The example's description.

### from\_lines

```
from_lines(lines: Sequence[DocLine]) -> ExampleTag
```

Parse an example's summary, code, language, and description.

Parameters:

- #### **`lines`**

  (`Sequence[DocLine]`) –

  The documentation lines containing the example and its sections.

Returns:

- `ExampleTag` –

  An example tag with the parsed sections.

## ExitTag

```
ExitTag(code: str, description: str)
```

Bases: `ValueDescTag`

A tag representing an exit code.

Methods:

- **`from_lines`** –

  Parse a value and its description from documentation lines.

Attributes:

- **`code`** (`str`) –

  The exit code value.
- **`description`** (`str`) –

  The exit code description.
- **`description_field_name`** (`str`) –

  The name of the field containing the description.
- **`tag`** (`str`) –

  The tag name used to identify exit codes.
- **`value_field_name`** (`str`) –

  The name of the field containing the exit code.

### code

```
code: str
```

The exit code value.

### description

```
description: str
```

The exit code description.

### description\_field\_name

```
description_field_name: str = 'description'
```

The name of the field containing the description.

### tag

```
tag: str = 'exit'
```

The tag name used to identify exit codes.

### value\_field\_name

```
value_field_name: str = 'code'
```

The name of the field containing the exit code.

### from\_lines

```
from_lines(lines: Sequence[DocLine]) -> Self
```

Parse a value and its description from documentation lines.

Parameters:

- #### **`lines`**

  (`Sequence[DocLine]`) –

  The documentation lines containing the value and description.

Returns:

- `Self` –

  A tag instance with the value and description stored in the configured fields.

## FileTag

```
FileTag(name: str, description: str)
```

Bases: `ValueDescTag`

A tag representing a file used by a script.

Methods:

- **`from_lines`** –

  Parse a value and its description from documentation lines.

Attributes:

- **`description`** (`str`) –

  The file description.
- **`description_field_name`** (`str`) –

  The name of the field containing the description.
- **`name`** (`str`) –

  The file name/path.
- **`tag`** (`str`) –

  The tag name used to identify files.
- **`value_field_name`** (`str`) –

  The name of the field containing the value.

### description

```
description: str
```

The file description.

### description\_field\_name

```
description_field_name: str = 'description'
```

The name of the field containing the description.

### name

```
name: str
```

The file name/path.

### tag

```
tag: str = 'file'
```

The tag name used to identify files.

### value\_field\_name

```
value_field_name: str = 'name'
```

The name of the field containing the value.

### from\_lines

```
from_lines(lines: Sequence[DocLine]) -> Self
```

Parse a value and its description from documentation lines.

Parameters:

- #### **`lines`**

  (`Sequence[DocLine]`) –

  The documentation lines containing the value and description.

Returns:

- `Self` –

  A tag instance with the value and description stored in the configured fields.

## FunctionTag

```
FunctionTag(
    prototype: str,
    brief: str,
    description: str,
    arguments: Sequence[str],
    preconditions: Sequence[str],
    return_codes: Sequence[str],
    seealso: Sequence[str],
    stderr: Sequence[str],
    stdin: Sequence[str],
    stdout: Sequence[str],
)
```

Bases: `Tag`

A tag representing a shell function.

Methods:

- **`from_lines`** –

  Parse a shell function's prototype and documentation sections.

Attributes:

- **`arguments`** (`Sequence[str]`) –

  The function's arguments.
- **`brief`** (`str`) –

  The function's summary.
- **`description`** (`str`) –

  The function's description.
- **`preconditions`** (`Sequence[str]`) –

  The function's preconditions.
- **`prototype`** (`str`) –

  The function's prototype.
- **`return_codes`** (`Sequence[str]`) –

  The function's return codes.
- **`seealso`** (`Sequence[str]`) –

  The function's "see also" information.
- **`stderr`** (`Sequence[str]`) –

  The function's standard error.
- **`stdin`** (`Sequence[str]`) –

  The function's standard input.
- **`stdout`** (`Sequence[str]`) –

  The function's standard output.

### arguments

```
arguments: Sequence[str]
```

The function's arguments.

### brief

```
brief: str
```

The function's summary.

### description

```
description: str
```

The function's description.

### preconditions

```
preconditions: Sequence[str]
```

The function's preconditions.

### prototype

```
prototype: str
```

The function's prototype.

### return\_codes

```
return_codes: Sequence[str]
```

The function's return codes.

### seealso

```
seealso: Sequence[str]
```

The function's "see also" information.

### stderr

```
stderr: Sequence[str]
```

The function's standard error.

### stdin

```
stdin: Sequence[str]
```

The function's standard input.

### stdout

```
stdout: Sequence[str]
```

The function's standard output.

### from\_lines

```
from_lines(lines: Sequence[DocLine]) -> FunctionTag
```

Parse a shell function's prototype and documentation sections.

Parameters:

- #### **`lines`**

  (`Sequence[DocLine]`) –

  The documentation lines containing the function and its sections.

Returns:

- `FunctionTag` –

  A function tag with the parsed prototype and documentation.

## HistoryTag

```
HistoryTag(text: str)
```

Bases: `TextTag`

A tag representing a script's history.

Methods:

- **`from_lines`** –

  Join documentation line values into a text tag.

Attributes:

- **`text`** (`str`) –

  The tag's text.

### text

```
text: str
```

The tag's text.

### from\_lines

```
from_lines(lines: Sequence[DocLine]) -> TextTag
```

Join documentation line values into a text tag.

Parameters:

- #### **`lines`**

  (`Sequence[DocLine]`) –

  The documentation lines to parse.

Returns:

- `TextTag` –

  A tag instance with line values joined by newline characters.

## LicenseTag

```
LicenseTag(text: str)
```

Bases: `TextTag`

A tag representing a license.

Methods:

- **`from_lines`** –

  Join documentation line values into a text tag.

Attributes:

- **`text`** (`str`) –

  The tag's text.

### text

```
text: str
```

The tag's text.

### from\_lines

```
from_lines(lines: Sequence[DocLine]) -> TextTag
```

Join documentation line values into a text tag.

Parameters:

- #### **`lines`**

  (`Sequence[DocLine]`) –

  The documentation lines to parse.

Returns:

- `TextTag` –

  A tag instance with line values joined by newline characters.

## NoteTag

```
NoteTag(text: str)
```

Bases: `TextTag`

A tag representing a note.

Methods:

- **`from_lines`** –

  Join documentation line values into a text tag.

Attributes:

- **`text`** (`str`) –

  The tag's text.

### text

```
text: str
```

The tag's text.

### from\_lines

```
from_lines(lines: Sequence[DocLine]) -> TextTag
```

Join documentation line values into a text tag.

Parameters:

- #### **`lines`**

  (`Sequence[DocLine]`) –

  The documentation lines to parse.

Returns:

- `TextTag` –

  A tag instance with line values joined by newline characters.

## OptionTag

```
OptionTag(
    short: str,
    long: str,
    positional: str,
    default: str,
    group: str,
    description: str,
)
```

Bases: `Tag`

A tag representing a command-line option.

Methods:

- **`from_lines`** –

  Parse an option's flags, arguments, default value, group, and description.

Attributes:

- **`default`** (`str`) –

  The option default value.
- **`description`** (`str`) –

  The option description.
- **`group`** (`str`) –

  The option group.
- **`long`** (`str`) –

  The option long flag.
- **`positional`** (`str`) –

  The option positional arguments.
- **`short`** (`str`) –

  The option short flag.
- **`signature`** (`str`) –

  The signature of the option.

### default

```
default: str
```

The option default value.

### description

```
description: str
```

The option description.

### group

```
group: str
```

The option group.

### long

```
long: str
```

The option long flag.

### positional

```
positional: str
```

The option positional arguments.

### short

```
short: str
```

The option short flag.

### signature

```
signature: str
```

The signature of the option.

### from\_lines

```
from_lines(lines: Sequence[DocLine]) -> OptionTag
```

Parse an option's flags, arguments, default value, group, and description.

Parameters:

- #### **`lines`**

  (`Sequence[DocLine]`) –

  The documentation lines containing the option and its sections.

Returns:

- `OptionTag` –

  An option tag with the parsed signature and supporting information.

## PromptTag

```
PromptTag(name: str, description: str)
```

Bases: `ValueDescTag`

A tag representing a shell prompt.

Methods:

- **`from_lines`** –

  Parse a value and its description from documentation lines.

Attributes:

- **`description`** (`str`) –

  The prompt description.
- **`description_field_name`** (`str`) –

  The name of the field containing the description.
- **`name`** (`str`) –

  The prompt name, such as PS1.
- **`tag`** (`str`) –

  The tag name used to identify prompts.
- **`value_field_name`** (`str`) –

  The name of the field containing the value.

### description

```
description: str
```

The prompt description.

### description\_field\_name

```
description_field_name: str = 'description'
```

The name of the field containing the description.

### name

```
name: str
```

The prompt name, such as PS1.

### tag

```
tag: str = 'prompt'
```

The tag name used to identify prompts.

### value\_field\_name

```
value_field_name: str = 'name'
```

The name of the field containing the value.

### from\_lines

```
from_lines(lines: Sequence[DocLine]) -> Self
```

Parse a value and its description from documentation lines.

Parameters:

- #### **`lines`**

  (`Sequence[DocLine]`) –

  The documentation lines containing the value and description.

Returns:

- `Self` –

  A tag instance with the value and description stored in the configured fields.

## SeealsoTag

```
SeealsoTag(text: str)
```

Bases: `TextTag`

A tag representing "See Also" information.

Methods:

- **`from_lines`** –

  Join documentation line values into a text tag.

Attributes:

- **`text`** (`str`) –

  The tag's text.

### text

```
text: str
```

The tag's text.

### from\_lines

```
from_lines(lines: Sequence[DocLine]) -> TextTag
```

Join documentation line values into a text tag.

Parameters:

- #### **`lines`**

  (`Sequence[DocLine]`) –

  The documentation lines to parse.

Returns:

- `TextTag` –

  A tag instance with line values joined by newline characters.

## StderrTag

```
StderrTag(text: str)
```

Bases: `TextTag`

A tag representing the standard error of a script/function.

Methods:

- **`from_lines`** –

  Join documentation line values into a text tag.

Attributes:

- **`text`** (`str`) –

  The tag's text.

### text

```
text: str
```

The tag's text.

### from\_lines

```
from_lines(lines: Sequence[DocLine]) -> TextTag
```

Join documentation line values into a text tag.

Parameters:

- #### **`lines`**

  (`Sequence[DocLine]`) –

  The documentation lines to parse.

Returns:

- `TextTag` –

  A tag instance with line values joined by newline characters.

## StdinTag

```
StdinTag(text: str)
```

Bases: `TextTag`

A tag representing the standard input of a script/function.

Methods:

- **`from_lines`** –

  Join documentation line values into a text tag.

Attributes:

- **`text`** (`str`) –

  The tag's text.

### text

```
text: str
```

The tag's text.

### from\_lines

```
from_lines(lines: Sequence[DocLine]) -> TextTag
```

Join documentation line values into a text tag.

Parameters:

- #### **`lines`**

  (`Sequence[DocLine]`) –

  The documentation lines to parse.

Returns:

- `TextTag` –

  A tag instance with line values joined by newline characters.

## StdoutTag

```
StdoutTag(text: str)
```

Bases: `TextTag`

A tag representing the standard output of a script/function.

Methods:

- **`from_lines`** –

  Join documentation line values into a text tag.

Attributes:

- **`text`** (`str`) –

  The tag's text.

### text

```
text: str
```

The tag's text.

### from\_lines

```
from_lines(lines: Sequence[DocLine]) -> TextTag
```

Join documentation line values into a text tag.

Parameters:

- #### **`lines`**

  (`Sequence[DocLine]`) –

  The documentation lines to parse.

Returns:

- `TextTag` –

  A tag instance with line values joined by newline characters.

## Tag

Base class for tags.

Methods:

- **`from_lines`** –

  Parse a sequence of lines into a tag instance.

### from\_lines

```
from_lines(lines: Sequence[DocLine]) -> Tag
```

Parse a sequence of lines into a tag instance.

Parameters:

- #### **`lines`**

  (`Sequence[DocLine]`) –

  The sequence of lines to parse.

Returns:

- `Tag` –

  A tag instance.

## Template

```
Template(
    env_or_directory: str | Environment,
    base_template: str,
    context: dict[str, Any] | None = None,
    filters: dict[str, Any] | None = None,
)
```

Shellman templates.

Parameters:

- ### **`env_or_directory`**

  (`str | Environment`) –

  Jinja environment or directory to load environment from.
- ### **`base_template`**

  (`str`) –

  The template file to use.
- ### **`context`**

  (`dict[str, Any] | None`, default: `None` ) –

  Base context to render with.
- ### **`filters`**

  (`dict[str, Any] | None`, default: `None` ) –

  Base filters to add to the environment.

Methods:

- **`render`** –

  Render the template.

Attributes:

- **`base_template`** –

  The base template file.
- **`context`** –

  The base context.
- **`env`** (`Environment`) –

  The Jinja environment.
- **`template`** (`Template`) –

  The corresponding Jinja template.

### base\_template

```
base_template = base_template
```

The base template file.

### context

```
context = context or {}
```

The base context.

### env

```
env: Environment
```

The Jinja environment.

### template

```
template: Template
```

The corresponding Jinja template.

### render

```
render(**kwargs: Any) -> str
```

Render the template.

Parameters:

- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Keyword arguments passed to Jinja's render method.

Returns:

- `str` –

  The rendered text.

## TextTag

```
TextTag(text: str)
```

Bases: `Tag`

A simple tag holding text only.

Methods:

- **`from_lines`** –

  Join documentation line values into a text tag.

Attributes:

- **`text`** (`str`) –

  The tag's text.

### text

```
text: str
```

The tag's text.

### from\_lines

```
from_lines(lines: Sequence[DocLine]) -> TextTag
```

Join documentation line values into a text tag.

Parameters:

- #### **`lines`**

  (`Sequence[DocLine]`) –

  The documentation lines to parse.

Returns:

- `TextTag` –

  A tag instance with line values joined by newline characters.

## TrapTag

```
TrapTag(name: str, description: str)
```

Bases: `ValueDescTag`

A tag representing a shell trap.

Methods:

- **`from_lines`** –

  Parse a value and its description from documentation lines.

Attributes:

- **`description`** (`str`) –

  The trap description.
- **`description_field_name`** (`str`) –

  The name of the field containing the description.
- **`name`** (`str`) –

  The signal or event name handled by the trap.
- **`tag`** (`str`) –

  The tag name used to identify traps.
- **`value_field_name`** (`str`) –

  The name of the field containing the value.

### description

```
description: str
```

The trap description.

### description\_field\_name

```
description_field_name: str = 'description'
```

The name of the field containing the description.

### name

```
name: str
```

The signal or event name handled by the trap.

### tag

```
tag: str = 'trap'
```

The tag name used to identify traps.

### value\_field\_name

```
value_field_name: str = 'name'
```

The name of the field containing the value.

### from\_lines

```
from_lines(lines: Sequence[DocLine]) -> Self
```

Parse a value and its description from documentation lines.

Parameters:

- #### **`lines`**

  (`Sequence[DocLine]`) –

  The documentation lines containing the value and description.

Returns:

- `Self` –

  A tag instance with the value and description stored in the configured fields.

## UsageTag

```
UsageTag(program: str, command: str)
```

Bases: `Tag`

A tag representing the command-line usage of a script.

Methods:

- **`from_lines`** –

  Parse a program name and its command-line usage.

Attributes:

- **`command`** (`str`) –

  The command-line usage.
- **`program`** (`str`) –

  The program name.

### command

```
command: str
```

The command-line usage.

### program

```
program: str
```

The program name.

### from\_lines

```
from_lines(lines: Sequence[DocLine]) -> UsageTag
```

Parse a program name and its command-line usage.

Parameters:

- #### **`lines`**

  (`Sequence[DocLine]`) –

  A non-empty sequence of documentation lines starting with the program name.

Returns:

- `UsageTag` –

  A usage tag with the program name and the remaining text as its command.

## ValueDescTag

```
ValueDescTag()
```

Bases: `Tag`

A tag holding a value and a description.

Methods:

- **`from_lines`** –

  Parse a value and its description from documentation lines.

Attributes:

- **`description_field_name`** (`str`) –

  The name of the field containing the description.
- **`tag`** (`str`) –

  The tag name.
- **`value_field_name`** (`str`) –

  The name of the field containing the value.

### description\_field\_name

```
description_field_name: str = 'description'
```

The name of the field containing the description.

### tag

```
tag: str
```

The tag name.

### value\_field\_name

```
value_field_name: str = 'name'
```

The name of the field containing the value.

### from\_lines

```
from_lines(lines: Sequence[DocLine]) -> Self
```

Parse a value and its description from documentation lines.

Parameters:

- #### **`lines`**

  (`Sequence[DocLine]`) –

  The documentation lines containing the value and description.

Returns:

- `Self` –

  A tag instance with the value and description stored in the configured fields.

## VersionTag

```
VersionTag(text: str)
```

Bases: `TextTag`

A tag representing a version.

Methods:

- **`from_lines`** –

  Join documentation line values into a text tag.

Attributes:

- **`text`** (`str`) –

  The tag's text.

### text

```
text: str
```

The tag's text.

### from\_lines

```
from_lines(lines: Sequence[DocLine]) -> TextTag
```

Join documentation line values into a text tag.

Parameters:

- #### **`lines`**

  (`Sequence[DocLine]`) –

  The documentation lines to parse.

Returns:

- `TextTag` –

  A tag instance with line values joined by newline characters.

## console\_width

```
console_width(default: int = 80) -> int
```

Return current console width.

Parameters:

- ### **`default`**

  (`int`, default: `80` ) –

  The default value if width cannot be retrieved.

Returns:

- `int` –

  The console width.

## do\_body

```
do_body(
    string_or_list: str | Sequence[str],
    delimiter: str = " ",
) -> str | None
```

Get the body of a text.

Parameters:

- ### **`string_or_list`**

  (`str | Sequence[str]`) –

  Given text.

Returns:

- `str | None` –

  The text's body.

## do\_escape

```
do_escape(
    value: str, except_starts_with: list[str] | None = None
) -> str
```

Escape (HTML) given text.

Parameters:

- ### **`except_starts_with`**

  (`list[str] | None`, default: `None` ) –

  Each line starting with at least one of the prefixes listed in this parameter will not be escaped.

Returns:

- `str` –

  The escaped text.

## do\_firstline

```
do_firstline(
    string_or_list: str | Sequence[str],
) -> str | None
```

Get the first line of a text.

Parameters:

- ### **`string_or_list`**

  (`str | Sequence[str]`) –

  Given text.

Returns:

- `str | None` –

  The text's first line.

## do\_firstword

```
do_firstword(string: str, delimiters: str = ' ') -> str
```

Get the first word of a string.

Parameters:

- ### **`string`**

  (`str`) –

  The string.
- ### **`delimiters`**

  (`str`, default: `' '` ) –

  The delimiter characters.

Returns:

- `str` –

  The string's first word.

## do\_format

```
do_format(string: str, *args: Any, **kwargs: Any) -> str
```

Override Jinja's format filter to use format method instead of % operator.

Parameters:

- ### **`string`**

  (`str`) –

  The string to format.
- ### **`*args`**

  (`Any`, default: `()` ) –

  Arguments passed to `str.format`.
- ### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Keyword arguments passed to `str.format`.

Returns:

- `str` –

  The formatted string.

## do\_groffauto

```
do_groffauto(string: str, *, escape: bool = True) -> str
```

Convert a string to the Groff format.

Parameters:

- ### **`string`**

  (`str`) –

  The string to convert.
- ### **`escape`**

  (`bool`, default: `True` ) –

  Whether to escape the result.

Returns:

- `str` –

  A Groff string.

## do\_groffautoemphasis

```
do_groffautoemphasis(string: str) -> str
```

Automatically mark uppercase words as Groff emphasis.

Parameters:

- ### **`string`**

  (`str`) –

  The string to convert.

Returns:

- `str` –

  The updated string.

## do\_groffautoescape

```
do_groffautoescape(string: str) -> str
```

Automatically Groff-escape dashes, single/double quotes, dots and dollar signs in a string.

Parameters:

- ### **`string`**

  (`str`) –

  The string to escape.

Returns:

- `str` –

  The escaped string.

## do\_groffautostrong

```
do_groffautostrong(string: str) -> str
```

Automatically mark words starting with `-` or `--` as Groff strong.

Parameters:

- ### **`string`**

  (`str`) –

  The string to convert.

Returns:

- `str` –

  The updated string.

## do\_groffemphasis

```
do_groffemphasis(string: str) -> str
```

Mark a string as Groff emphasis.

Parameters:

- ### **`string`**

  (`str`) –

  The string to convert

Returns:

- `str` –

  The updated string.

## do\_groffstrong

```
do_groffstrong(string: str) -> str
```

Mark a string as Groff strong.

Parameters:

- ### **`string`**

  (`str`) –

  The string to convert.

Returns:

- `str` –

  The updated string.

## do\_groupby

```
do_groupby(
    environment: Environment,
    value: Sequence[Any],
    attribute: str,
    *,
    sort: bool = True,
) -> list[tuple[str, list[Any]]]
```

Override Jinja's groupby filter to add un(sort) option.

Parameters:

- ### **`environment`**

  (`Environment`) –

  Passed by Jinja.
- ### **`value`**

  (`Sequence[Any]`) –

  The value to group.
- ### **`attribute`**

  (`str`) –

  The attribute to use for grouping/sorting.

Returns:

- `list[tuple[str, list[Any]]]` –

  The value grouped by the given attribute.

## do\_smartwrap

```
do_smartwrap(
    text: str,
    indent: int = 4,
    width: int | None = None,
    *,
    indentfirst: bool = True,
) -> str
```

Smartly wrap the given text.

Parameters:

- ### **`text`**

  (`str`) –

  The text to wrap.
- ### **`indent`**

  (`int`, default: `4` ) –

  The indentation to use (number of spaces).
- ### **`width`**

  (`int | None`, default: `None` ) –

  The desired text width.
- ### **`indentfirst`**

  (`bool`, default: `True` ) –

  Whether to indent the first line too.

Returns:

- `str` –

  The wrapped text.

## get\_parser

```
get_parser() -> ArgumentParser
```

Return the CLI argument parser.

Returns:

- `ArgumentParser` –

  An argparse parser.

## main

```
main(args: list[str] | None = None) -> int
```

Run the main program.

This function is executed when you type `shellman` or `python -m shellman`.

Get the file to parse, construct a Doc object, get file's doc, get the according formatter class, instantiate it with acquired doc and write on specified file (stdout by default).

Parameters:

- ### **`args`**

  (`list[str] | None`, default: `None` ) –

  Arguments passed from the command line.

Returns:

- `int` –

  An exit code.

## cli

Deprecated. Import directly from `shellman` instead.

## context

Deprecated. Import directly from `shellman` instead.

## reader

Deprecated. Import directly from `shellman` instead.

## tags

Deprecated. Import directly from `shellman` instead.

## templates

Deprecated. Import directly from `shellman` instead.

Modules:

- **`filters`** –

  Deprecated. Import directly from `shellman` instead.

### filters

Deprecated. Import directly from `shellman` instead.
