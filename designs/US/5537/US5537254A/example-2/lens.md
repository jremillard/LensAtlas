# Zoom lens, 5 elements, 19 to 37.04 mm, f/8 to 11.3

- lens: US5537254A/example-2
- source: US5537254A
- example: Example 2 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 19 to 37.04
- f_number: 8 to 11.3
- half_field_deg: 32.56 to 17.34
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Compact small format zoom lens". It has 5
elements with spherical surfaces only. The focal length is 19 to 37.04 mm at f/8 to 11.3, with a
half field of 32.56 to 17.34 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm), see the notes.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 |
|---|---|---|---|---|---|
| 1 | 19 | 8 | 32.56 | 10.92 | 10.15911 |
| 2 | 26.51 | not given | not given | 5.871 | 14.8457 |
| 3 | 37.04 | 11.3 | 17.34 | 2.236 | 21.42234 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.1746 | 1.5 | 1.62 / 60.3 | element 1 |
| 2 | 8.14434 | 3.875 | air |  |
| 3 | 8.4413 | 1.732 | 1.603 / 38 | element 2 |
| 4 | 10.3567 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 9.69994 | 4.758 | 1.487 / 70.4 | element 3 |
| 7 | -5.33844 | 1.191 | 1.724 / 38.1 | element 4 |
| 8 | -10.8065 | 13.014 | air |  |
| 9 | -6.32998 | 1.2 | 1.62 / 60.3 | element 5 |
| 10 | -12.3027 | d10 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19 | mm | 0.18 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 26.51 | mm | 0.25 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 37.04 | mm | 0.35 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the back focus of the three settings as 10, 14.65 and 21.16 mm.
- The patent says that index and Abbe number are for the e line (546.1 nm). They are those of the d
  line: with them all focal lengths, also those of the two groups, come out about 1 % too long. With
  the indexes of the same glasses at the e line all printed focal lengths and back focuses follow to
  0.1 %. So the focal lengths are those at the e line.
- A negative front group and a positive rear group, which move for zooming. The stop moves with the
  rear group.
- The patent also prints the focal lengths of the two groups: -23.40 and 14.47 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
