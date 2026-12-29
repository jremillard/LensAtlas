# Zoom lens, 7 elements, 22.88 to 57.6 mm, f/5 to 10.09

- lens: US6185050B1/table-13
- source: US6185050B1
- example: Table 13, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.88 to 57.6
- f_number: 5 to 10.09
- half_field_deg: 36.45 to 16.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens having two lens groups". It has 7
elements and 4 aspheric surfaces. The focal length is 22.88 to 57.6 mm at f/5 to 10.09, with a half
field of 36.45 to 16.58 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 22.88 | 5 | 36.45 | 7.97 | 4.441985 |
| 2 | 34.64 | not given | not given | 4.83 | 13.658962 |
| 3 | 57.6 | 10.09 | 16.58 | 2.4 | 31.64142 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.028 | 1.7 | 1.58313 / 59.4 | element 1, asphere |
| 2 | 157.435 | 1 | air | asphere |
| 3 | -21.489 | 0.7 | 1.834 / 37.2 | element 2 |
| 4 | 32.423 | 2 | air |  |
| 5 | 102.535 | 0.6 | 1.834 / 37.2 | element 3 |
| 6 | 10.415 | 2.61 | 1.54072 / 47.2 | element 4 |
| 7 | -15.255 | 0.2 | air |  |
| 8 | 22.571 | 2.09 | 1.48749 / 70.2 | element 5 |
| 9 | -11.23 | d9 | air |  |
| 10 | 172.4 | 1.7 | 1.583 / 30 | element 6, asphere |
| 11 | 169.3 | 4.38 | air | asphere |
| 12 | -7.031 | 0.8 | 1.7725 / 49.6 | element 7 |
| 13 | -25.479 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.9428 | -4.0052E-05 | -4.0035E-06 | -1.183E-07 | -4.626E-09 | 0 |
| 2 | 566.48 | 2.3061E-05 | -2.8567E-06 | -1.927E-07 | -1.9432E-09 | 0 |
| 10 | 736.36 | 2.2784E-04 | 1.4286E-06 | 2.1477E-07 | -3.2261E-09 | 3.2913E-11 |
| 11 | 769.79 | 1.8396E-05 | 3.9823E-06 | -7.0654E-09 | 4.6889E-10 | 4.9756E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.88 | mm | 0.0915 | printed | lens table of Table 13 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.44 | mm | 0.0178 | printed | lens table of Table 13 in text.md |
| f_2 | focal length | position 2 | 34.64 | mm | 0.139 | printed | lens table of Table 13 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4.44 | mm | 0.0178 | printed | lens table of Table 13 in text.md |
| f_3 | focal length | position 3 | 57.6 | mm | 0.23 | printed | lens table of Table 13 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4.44 | mm | 0.0288 | printed | lens table of Table 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 13.659),
  `bf_3` (calculated 31.6414). The patent means something else, or the number was misread.
