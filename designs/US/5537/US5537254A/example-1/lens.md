# Zoom lens, 4 elements, 22.65 to 42.74 mm, f/8 to 12.3

- lens: US5537254A/example-1
- source: US5537254A
- example: Example 1 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.65 to 42.74
- f_number: 8 to 12.3
- half_field_deg: 23.32 to 14.96
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Compact small format zoom lens". It has 4
elements with spherical surfaces only. The focal length is 22.65 to 42.74 mm at f/8 to 12.3, with a
half field of 23.32 to 14.96 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm), see the notes.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 |
|---|---|---|---|---|---|
| 1 | 22.65 | 8 | 23.32 | 7.9 | 7.181218 |
| 2 | 31.11 | not given | not given | 4.216 | 11.13712 |
| 3 | 42.74 | 12.3 | 14.96 | 1.531 | 16.56815 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.7918 | 1.2 | 1.788 / 47.4 | element 1 |
| 2 | -244.544 | d2 | air |  |
| 3 | infinity | 1 | air | stop |
| 4 | 11.7621 | 2.291 | 1.501 / 56.4 | element 2 |
| 5 | -5.02512 | 1 | 1.75 / 35 | element 3 |
| 6 | -9.21898 | 15.969 | air |  |
| 7 | -7.31266 | 1.2 | 1.713 / 53.8 | element 4 |
| 8 | -19.009 | d8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.65 | mm | 0.29 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 31.11 | mm | 0.37 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 42.74 | mm | 0.46 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the back focus of the three settings as 7.01, 10.92 and 16.3 mm.
- The patent says that index and Abbe number are for the e line (546.1 nm). They are those of the d
  line: with them all focal lengths, also those of the two groups, come out about 1 % too long. With
  the indexes of the same glasses at the e line all printed focal lengths and back focuses follow to
  0.1 %. So the focal lengths are those at the e line.
- A negative front group and a positive rear group, which move for zooming. The stop moves with the
  rear group.
- The patent also prints the focal lengths of the two groups: -25.75 and 11.92 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
