# Camera lens, 5 elements, 39.6 to 73.3 mm, f/5.6 to 10.3

- lens: US6404562B1/example-4
- source: US6404562B1
- example: Example 4, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.6 to 73.3
- f_number: 5.6 to 10.3
- half_field_deg: 28 to 16
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Corporation from the patent "Zoom lens". It has 5 elements and 4 aspheric
surfaces. The focal length is 39.6 to 73.3 mm at f/5.6 to 10.3, with a half field of 28 to 16
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.8 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 39.6 | 5.6 | 28 | 17.25 | 6.651865 |
| 2 | 54.01 | not given | not given | 9.44 | 23.344167 |
| 3 | 73.3 | 10.3 | 16 | 3.8 | 45.658883 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1805.078 | 3 | 1.525 / 56 | element 1, asphere |
| 2 | -17.348 | 1 | air |  |
| 3 | -22.352 | 1.8 | 1.583 / 30 | element 2 |
| 4 | -5313.28 | 2.94 | air | asphere |
| 5 | -28.21 | 4.5 | 1.62299 / 58.2 | element 3 |
| 6 | -13.081 | d6 | air |  |
| 7 | -72.83 | 2.2 | 1.525 / 56 | element 4, asphere |
| 8 | -73.738 | 6.6 | air | asphere |
| 9 | -11.7 | 2 | 1.525 / 56 | element 5 |
| 10 | -31.13 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -550790 | -1.2975E-04 | -2.8581E-07 | 3.0098E-09 | -6.8519E-12 |
| 4 | 2.5669 | 6.3834E-05 | -8.1136E-07 | 6.3021E-09 | -6.3671E-11 |
| 7 | 48.682 | 5.6343E-05 | 2.0704E-06 | -3.5854E-08 | 2.2264E-10 |
| 8 | 239.07 | -6.1612E-05 | 2.7406E-06 | -3.9821E-08 | 1.9414E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.6 | mm | 0.158 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 54.01 | mm | 0.216 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 73.3 | mm | 0.293 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface with power | position 1 | 6.66 | mm | 0.0266 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface with power | position 3 | 45.67 | mm | 0.183 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The table of spaces prints 36.60 for the first focal length, the head of the table 39.60. The lens
  has 39.6.
