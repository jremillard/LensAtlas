# Zoom lens, 11 elements, 24.7 to 101.901 mm, f/3.59 to 5.76

- lens: US5585970A/embodiment-3
- source: US5585970A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 101.901
- f_number: 3.59 to 5.76
- half_field_deg: 42.55 to 11.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with high zoom ratio". It has 11
elements and 3 aspheric surfaces. The focal length is 24.7 to 101.901 mm at f/3.59 to 5.76, with a
half field of 42.55 to 11.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d17 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 24.7 | 3.59 | 42.55 | 58.653 | 2.5 | 17.097 | 38.093282 |
| 2 | 49.0001 | not given | not given | 19.0236 | 7.1476 | 8.6575 | 57.460081 |
| 3 | 101.9008 | 5.76 | 11.95 | 2 | 7.8945 | 2 | 108.029787 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.2235 | 2 | 1.80411 / 46.53 | element 1 |
| 2 | 25.8606 | 10.1 | air |  |
| 3 | -216.8961 | 2 | 1.48749 / 70.45 | element 2, asphere |
| 4 | 48.2166 | 0.15 | air |  |
| 5 | 37.4402 | 4.3 | 1.86074 / 23.01 | element 3 |
| 6 | 71.0656 | d6 | air |  |
| 7 | 35.189 | 5.2 | 1.48749 / 70.45 | element 4, asphere |
| 8 | -59.4696 | 0.1 | air |  |
| 9 | 35.2772 | 5.5 | 1.48749 / 70.45 | element 5 |
| 10 | -42.1373 | 1.1 | 1.86074 / 23.01 | element 6 |
| 11 | -158.5682 | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | -147.4506 | 2.8 | 1.86074 / 23.01 | element 7 |
| 14 | -32.0581 | 1 | 1.54814 / 45.87 | element 8 |
| 15 | 49.9889 | 1.4 | air |  |
| 16 | -104.5431 | 1.1 | 1.80411 / 46.53 | element 9 |
| 17 | 104.5446 | d17 | air |  |
| 18 | 844.4847 | 1.2 | 1.86074 / 23.01 | element 10, asphere |
| 19 | 54.0396 | 4.3 | 1.76684 / 46.79 | element 11 |
| 20 | -54.0396 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.119E-06 | 3.738E-09 | -8.468E-12 | 1.897E-14 |
| 7 | 0 | -3.464E-06 | -2.286E-09 | 6.15E-12 | -3.735E-15 |
| 18 | 0 | -7.748E-06 | -1.29E-09 | -1.497E-10 | 4.915E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.0934 | mm | 0.152 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 49.0001 | mm | 0.196 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 57.4602 | mm | 0.23 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 101.9008 | mm | 0.408 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 108.03 | mm | 0.432 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
