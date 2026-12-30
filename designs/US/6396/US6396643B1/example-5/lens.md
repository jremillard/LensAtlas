# Zoom lens, 8 elements, 39.768 to 131.578 mm, f/5.48 to 15.98

- lens: US6396643B1/example-5
- source: US6396643B1
- example: Example 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.768 to 131.578
- f_number: 5.48 to 15.98
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 8 elements and 6
aspheric surfaces. The focal length is 39.768 to 131.578 mm at f/5.48 to 15.98. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d16 |
|---|---|---|---|---|---|
| 1 | 39.768 | 5.479 | not given | 9.5307 | 8.562775 |
| 2 | 74.919 | 9.575 | not given | 3.7609 | 34.841451 |
| 3 | 131.578 | 15.979 | not given | 0.95 | 77.199501 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.9549 | 0.6 | 1.78763 / 48.71 | element 1 |
| 2 | -20.5621 | 0.2 | air |  |
| 3 | 11.8364 | 2.7 | 1.497 / 81.54 | element 2, asphere |
| 4 | -11.2818 | 0.284 | air |  |
| 5 | -10.081 | 0.77 | 1.603 / 65.44 | element 3 |
| 6 | -13.2539 | 0.7774 | air |  |
| 7 | infinity | 0.6 | air | stop |
| 8 | 63.4406 | 0.777 | 1.741 / 52.64 | element 4 |
| 9 | 12.6523 | 2.9298 | 1.53996 / 59.46 | element 5 |
| 10 | -271.028 | d10 | air | asphere |
| 11 | -17.4795 | 1.2929 | 1.7859 / 44.2 | element 6, asphere |
| 12 | -43.2034 | 0.5599 | air |  |
| 13 | 48.3374 | 3.6 | 1.84666 / 23.78 | element 7, asphere |
| 14 | -62.1058 | 3.7829 | air | asphere |
| 15 | -9.2296 | 1.5412 | 1.7725 / 49.6 | element 8, asphere |
| 16 | -30.6787 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 10 | 0 | 2.7907E-04 | 6.8624E-07 | 6.8718E-08 | 8.8697E-10 |
| 11 | 0 | 7.6875E-04 | -1.6229E-05 | 2.1758E-07 | -7.9528E-10 |
| 13 | -58.6725 | -7.7189E-04 | 7.9895E-06 | 7.2891E-08 | -1.8624E-09 |
| 14 | 0 | -3.3632E-04 | -5.5749E-07 | 8.7051E-08 | -8.1132E-10 |
| 15 | 0 | -2.1892E-05 | -1.1898E-07 | 1.2703E-08 | 1.7994E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.768 | mm | 0.159 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.563 | mm | 0.0343 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 74.919 | mm | 0.3 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 34.843 | mm | 0.139 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 131.578 | mm | 0.526 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 77.201 | mm | 0.309 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
