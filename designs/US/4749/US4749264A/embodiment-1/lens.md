# Camera lens, 6 elements, 59.999 mm, f/2.8

- lens: US4749264A/embodiment-1
- source: US4749264A
- example: TABLE 2, Embodiment 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 59.999
- f_number: 2.8
- half_field_deg: 10.25
- wavelength_um: 0.5876
- reading: AI

## Description

A compact camera lens by Minolta with a front converter of two elements that makes it longer. It has
six elements. The focal length is 59.999 mm at f/2.8, with a half field of 10.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.836 | 9.144 | 1.5168 / 64.2 | element 1 |
| 2 | 63.217 | 11.886 | air |  |
| 3 | 26.231 | 7.354 | 1.7569 / 31.8 | element 2 |
| 4 | 13.117 | 3 | air |  |
| 5 | 12.751 | 3.826 | 1.7885 / 45.7 | element 3 |
| 6 | 34.311 | 0.9 | air |  |
| 7 | -58.87 | 2.247 | 1.6727 / 32.2 | element 4 |
| 8 | 11.206 | 1.078 | air |  |
| 9 | 56.3 | 1.061 | 1.65446 / 33.7 | element 5 |
| 10 | 10.264 | 4.162 | 1.805 / 41 | element 6 |
| 11 | -28.811 | 27.80388 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 60 | mm | 0.3 | printed | paragraph 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints an "apparent" focal length of 120 mm: the camera prints only the middle part of
  the picture, 2 times enlarged. The real focal length is 120 / 2 = 60 mm, and the table gives
  59.999. The printed field (20.5 degrees in all) is that of the small part.
- Surfaces 1 to 4 are the converter, 5 to 11 the camera lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
