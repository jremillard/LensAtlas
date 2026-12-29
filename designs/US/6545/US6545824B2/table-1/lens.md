# Zoom lens, 10 elements, 35 to 32.24 mm, f/3.6

- lens: US6545824B2/table-1
- source: US6545824B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 35 to 32.24
- f_number: 3.6
- half_field_deg: 44.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Corporation from the patent "Wide-angle lens system". It has 10 elements and 2
aspheric surfaces. The focal length is 35 to 32.24 mm at f/3.6, with a half field of 44.88 degrees.
The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d10 | d18 |
|---|---|---|---|---|---|---|
| 1 | 35 | 3.6 | 44.88 | 8.398 | 6.626 | 57.999561 |
| 2 | 32.24 | 3.6 | not given | 10.983 | 4.041 | 54.775401 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.53 | 2.4 | 1.7725 / 49.6 | element 1 |
| 2 | 24.551 | 10.724 | air |  |
| 3 | 163.125 | 2.4 | 1.804 / 46.6 | element 2 |
| 4 | 27.442 | 0.2 | 1.53256 / 45.9 | element 3 |
| 5 | 22.55 | 13.368 | air | asphere |
| 6 | 88.687 | 3.488 | 1.84666 / 23.8 | element 4 |
| 7 | 352.28 | d7 | air |  |
| 8 | 41.972 | 12.623 | 1.53202 / 49 | element 5 |
| 9 | -50.488 | 3 | 1.8061 / 40.9 | element 6 |
| 10 | -61.672 | d10 | air |  |
| 11 | infinity | 1.7 | air | stop in the patent, stop |
| 12 | 35.629 | 5.722 | 1.48749 / 70.2 | 11 in the patent, element 7 |
| 13 | -36.978 | 1.5 | 1.80147 / 36 | 12 in the patent, element 8 |
| 14 | 1894.821 | 12.172 | air | 13 in the patent |
| 15 | 108.674 | 3 | 1.80518 / 25.4 | 14 in the patent, element 9 |
| 16 | 36.129 | 1.08 | air | 15 in the patent |
| 17 | 91.811 | 3.599 | 1.58636 / 60.9 | 16 in the patent, element 10 |
| 18 | -45.628 | d18 | air | 17 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | -9.738E-07 | -4.28E-09 | -5.584E-12 |
| 18 | 0 | 5.442E-06 | 4.855E-09 | 7.14E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 58 | mm | 0.232 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 32.24 | mm | 0.129 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 58 | mm | 0.232 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 54.7754). The
  patent means something else, or the number was misread.
