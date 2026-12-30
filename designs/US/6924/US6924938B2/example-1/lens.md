# Zoom lens, 11 elements, 5.902 to 17.707 mm

- lens: US6924938B2/example-1
- source: US6924938B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.902 to 17.707
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera, and mobile information
terminal". It has 11 elements and 2 aspheric surfaces. The focal length is 5.902 to 17.707 mm. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.902 | not given | not given | 1 | 7.68 | 7.877 | 0.999501 |
| 2 | 10.688 | not given | not given | 2.377 | 2.188 | 13.362 | 0.999447 |
| 3 | 17.707 | not given | not given | 12.868 | 1.002 | 14.538 | 0.99917 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.282 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 28.671 | 2.898 | 1.48749 / 70.4 | element 2 |
| 3 | 174.021 | 0.1 | air |  |
| 4 | 24.552 | 2.568 | 1.72916 / 54.7 | element 3 |
| 5 | 99.447 | d5 | air |  |
| 6 | 17.989 | 0.8 | 1.883 / 40.8 | element 4, asphere |
| 7 | 4.91 | 4.778 | air |  |
| 8 | -9.828 | 0.8 | 1.58313 / 59.5 | element 5 |
| 9 | 7.598 | 1.483 | 1.80518 / 25.5 | element 6 |
| 10 | 1630.729 | d10 | air |  |
| 11 | infinity | 0.1 | air | stop |
| 12 | 10.68 | 3.012 | 1.5168 / 64.2 | element 7, asphere |
| 13 | -8.429 | 1.837 | air |  |
| 14 | 41.562 | 0.8 | 1.84666 / 23.8 | element 8 |
| 15 | 13.393 | 2.091 | 1.7495 / 35 | element 9 |
| 16 | -3.828 | 0.8 | 1.68893 / 31.2 | element 10 |
| 17 | 5.954 | 0.991 | air |  |
| 18 | 8.271 | 2.061 | 1.497 / 81.6 | element 11 |
| 19 | -13.509 | d19 | air |  |
| 20 | infinity | 1.98 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -2.73185 | 1.43332E-04 | -3.9666E-06 | 1.1338E-07 | -1.45326E-09 |
| 12 | -3.57231 | -5.64058E-04 | -1.78799E-05 | 2.2616E-06 | -2.09146E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.902 | mm | 0.0236 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 10.688 | mm | 0.0428 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 17.707 | mm | 0.0708 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
