# Zoom lens, 7 elements, 28.38 to 54.866 mm, f/4 to 7.8

- lens: US5633760A/embodiment-8
- source: US5633760A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.38 to 54.866
- f_number: 4 to 7.8
- half_field_deg: 38.45 to 22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 7 elements and 3 aspheric
surfaces. The focal length is 28.38 to 54.866 mm at f/4 to 7.8, with a half field of 38.45 to 22
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d14 |
|---|---|---|---|---|---|
| 1 | 28.3799 | 4 | 38.45 | 11.9008 | 6.715769 |
| 2 | 40.1781 | not given | not given | 6.4986 | 19.786182 |
| 3 | 54.8657 | 7.8 | 22 | 3.0199 | 36.057674 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -118.115 | 1.3764 | 1.7424 / 49.4 | element 1, asphere |
| 2 | 31.1598 | 3.2239 | air | asphere |
| 3 | 27.2609 | 3.8163 | 1.66755 / 42 | element 2 |
| 4 | -27.0308 | 0.4001 | air |  |
| 5 | -16.0676 | 1.2558 | 1.80384 / 33.9 | element 3 |
| 6 | 15.7992 | 3.6623 | 1.57501 / 41.4 | element 4 |
| 7 | -18.1716 | 0.1256 | air |  |
| 8 | 49.2616 | 3.6163 | 1.5186 / 70.1 | element 5 |
| 9 | -15.3497 | 1.5463 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -41.2061 | 4.0025 | 1.7424 / 49.4 | element 6, asphere |
| 12 | -27.4875 | 5.2595 | air |  |
| 13 | -10.4981 | 1.2558 | 1.67003 / 47.1 | element 7 |
| 14 | -60.5192 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 3.457 | -1.71E-07 | 4.114E-08 | 2.723E-10 | -1.362E-11 |
| 2 | 9.47 | 3.709E-05 | 7.716E-08 | 3.758E-09 | -3.62E-11 |
| 11 | -2.863 | 3.606E-05 | 1.461E-07 | 6.054E-10 | 1.994E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.3799 | mm | 0.114 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 40.1781 | mm | 0.161 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 54.8657 | mm | 0.219 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
