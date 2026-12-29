# Camera lens, 13 elements, 36 mm

- lens: US4380376A/example-1
- source: US4380376A
- example: Example 1, in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Zoom objective". It has 13 elements with
spherical surfaces only. The focal length is 36 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 262.97106 | 2.5 | 1.80518 / 25.4 | element 1 |
| 2 | 77.86633 | 0.82 | air |  |
| 3 | 81.68581 | 8.15 | 1.62041 / 60.3 | element 2 |
| 4 | -233.25481 | 0.15 | air |  |
| 5 | 50.93572 | 4.21 | 1.6516 / 58.6 | element 3 |
| 6 | 168.84094 | 0.007 | air |  |
| 7 | 410.3958 | 1 | 1.7859 / 44.2 | element 4 |
| 8 | 33.49766 | 2.5 | air |  |
| 9 | 165.71959 | 2.48 | 1.80518 / 25.4 | element 5 |
| 10 | -58.57077 | 0.7 | 1.7859 / 44.2 | element 6 |
| 11 | 23.56871 | 4.36 | air |  |
| 12 | 27.80333 | 2.32 | 1.80518 / 25.4 | element 7 |
| 13 | 53.31014 | 32.809 | air |  |
| 14 | 40.56176 | 4 | 1.62041 / 60.3 | element 8 |
| 15 | 530.29479 | 0.15 | air |  |
| 16 | 33.64676 | 4.43 | 1.62041 / 60.3 | element 9 |
| 17 | 165.70311 | 5.69 | air |  |
| 18 | -52.11176 | 4.09 | 1.6668 / 33 | element 10 |
| 19 | 29.61205 | 3.91 | air |  |
| 20 | 164.83944 | 3.41 | 1.62299 / 58.2 | element 11 |
| 21 | -33.92492 | 1.17 | air |  |
| 22 | 150.08264 | 1.2 | 1.60342 / 38 | element 12 |
| 23 | 31.49986 | 5.78 | 1.6968 / 55.5 | element 13 |
| 24 | -412.30446 | 52.572274 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 52.573 | mm | 0.21 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 13 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
