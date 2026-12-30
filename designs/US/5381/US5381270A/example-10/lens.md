# Zoom lens, 8 elements, 36 to 68 mm, f/3.95 to 7.47

- lens: US5381270A/example-10
- source: US5381270A
- example: Example 10 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 3.95 to 7.47
- half_field_deg: 31 to 17.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Film Co., Ltd. from the patent "Compact zoom lens system". It has 8
elements with spherical surfaces only. The focal length is 36 to 68 mm at f/3.95 to 7.47, with a
half field of 31 to 17.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 1 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 36 | 3.95 | 31 | 7.73 | 10.89035 |
| 2 | 50 | not given | not given | 5.21 | 21.41335 |
| 3 | 68 | 7.47 | 17.65 | 3.5 | 34.902 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.809 | 2 | 1.5927 / 35.45 | element 1 |
| 2 | 23.76 | 1.77 | air |  |
| 3 | -15.597 | 0.8 | 1.7725 / 49.62 | element 2 |
| 4 | -61.422 | 4.09 | air |  |
| 5 | 30.344 | 1.95 | 1.84666 / 23.78 | element 3 |
| 6 | 9.708 | 3.18 | 1.5927 / 35.45 | element 4 |
| 7 | -38.45 | 0.2 | air |  |
| 8 | 20.17 | 2.84 | 1.497 / 81.61 | element 5 |
| 9 | -20.004 | d9 | air |  |
| 10 | 60.81 | 3.57 | 1.7552 / 27.53 | element 6 |
| 11 | -13.719 | 0.2 | air |  |
| 12 | -15.611 | 1.2 | 1.883 / 40.8 | element 7 |
| 13 | 54.078 | 3.78 | air |  |
| 14 | -9.361 | 1.3 | 1.883 / 40.8 | element 8 |
| 15 | -29.383 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Example 10 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Example 10 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | Example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that in all the examples it is 1.0 mm behind the forward lens group.
- Misprint corrected: the radius of surface 14 is -9.361, the text has lost the minus sign. With it
  the printed focal lengths follow at all three positions, and the printed telephoto ratio of 0.96.
- The table was read by an AI from the text of the patent and traced before it was taken.
