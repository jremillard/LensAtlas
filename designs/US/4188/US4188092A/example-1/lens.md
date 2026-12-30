# Camera lens, 11 elements, 1 mm, f/2

- lens: US4188092A/example-1
- source: US4188092A
- example: Example 1 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Retrofocus type wide-angle objective lens".
It has 11 elements with spherical surfaces only. The focal length is 1 mm at f/2, with a half field
of 42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.0408 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.4178 | 0.1346 | 1.58913 / 61.1 | element 1 |
| 2 | 14.7626 | 0.0082 | air |  |
| 3 | 1.2691 | 0.0612 | 1.68893 / 31.1 | element 2 |
| 4 | 0.5642 | 0.1892 | air |  |
| 5 | 1.3099 | 0.0979 | 1.59551 / 39.2 | element 3 |
| 6 | 2.8093 | 0.0938 | air |  |
| 7 | 2.6138 | 0.0408 | 1.58913 / 61.1 | element 4 |
| 8 | 0.5419 | 0.1744 | air |  |
| 9 | 1.8876 | 0.1306 | 1.80518 / 25.4 | element 5 |
| 10 | -2.9555 | 0.5203 | 1.62041 / 60.3 | element 6 |
| 11 | -6.9175 | 0.0816 | air |  |
| 12 | 19.2176 | 0.1714 | 1.804 / 46.6 | element 7 |
| 13 | -0.9078 | 0.1212 | air |  |
| 14 | -1.1481 | 0.0857 | 1.6968 / 55.5 | element 8 |
| 15 | -0.7869 | 0.0408 | 1.80518 / 25.4 | element 9 |
| 16 | 2.096 | 0.0551 | air |  |
| 17 | -4.841 | 0.1265 | 1.6968 / 55.5 | element 10 |
| 18 | -0.9381 | 0.0061 | air |  |
| 19 | 11.8518 | 0.1102 | 1.7725 / 49.6 | element 11 |
| 20 | -2.0774 | 1.502224 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The sum of all thicknesses is 2.2496, as printed.
- All lengths are given for a focal length of 1; the real lens has 24 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
