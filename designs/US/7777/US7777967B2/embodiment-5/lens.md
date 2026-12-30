# Zoom lens, 10 elements, 5.93 to 28.13 mm, f/2.74 to 4.91

- lens: US7777967B2/embodiment-5
- source: US7777967B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.93 to 28.13
- f_number: 2.74 to 4.91
- half_field_deg: 39.25 to 9.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera device and personal digital
assistant". It has 10 elements and 6 aspheric surfaces. The focal length is 5.93 to 28.13 mm at
f/2.74 to 4.91, with a half field of 39.25 to 9.58 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.93 | 2.74 | 39.25 | 35.38 | 0.98 | 8.93 | 3.06 | 0.989315 |
| 2 | 12.91 | not given | not given | 11.79 | 2.27 | 7.75 | 12.5 | 0.979258 |
| 3 | 28.13 | 4.91 | 9.58 | 1.02 | 7.25 | 12.57 | 27.46 | 0.987802 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.264 | 1 | 1.7433 / 49.22 | element 1 |
| 2 | 8.239 | 5.53 | air |  |
| 3 | 531.474 | 1.11 | 1.768 / 49.2 | element 2, asphere |
| 4 | 10.422 | 0.95 | air | asphere |
| 5 | 21.386 | 2.34 | 1.84666 / 23.78 | element 3 |
| 6 | 176.652 | d6 | air |  |
| 7 | 13.684 | 3.84 | 1.72825 / 28.32 | element 4 |
| 8 | 10.022 | 3.05 | 1.48749 / 70.44 | element 5 |
| 9 | -99.91 | 0.1 | air |  |
| 10 | 10.623 | 2.63 | 1.58913 / 61.25 | element 6, asphere |
| 11 | 486.189 | d11 | air | asphere |
| 12 | infinity | 1.5 | air | stop |
| 13 | 38.782 | 0.8 | 1.607 / 27 | element 7, asphere |
| 14 | 7.096 | 0.6 | air |  |
| 15 | 21.381 | 1.27 | 1.5168 / 64.2 | element 8 |
| 16 | 45.239 | 0.88 | 1.835 / 42.98 | element 9 |
| 17 | 27.954 | d17 | air |  |
| 18 | 15.797 | 2.67 | 1.5168 / 64.2 | element 10, asphere |
| 19 | -58.901 | d19 | air |  |
| 20 | infinity | 0.93 | 1.54892 / 69.31 |  |
| 21 | infinity | 0.8 | air |  |
| 22 | infinity | 0.5 | 1.5 / 64 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -6.72007E-06 | -1.1006E-06 | 2.47846E-08 | -1.31155E-10 |
| 4 | 0 | -1.96213E-04 | -3.10778E-06 | 5.6215E-08 | -5.91613E-10 |
| 10 | 0 | -6.31868E-05 | -1.00231E-06 | -2.51124E-08 | 3.74086E-11 |
| 11 | 0 | 1.03949E-05 | -6.97648E-07 | -1.80996E-08 | 1.84576E-10 |
| 13 | 0 | -8.53893E-05 | 4.18576E-06 | -5.2483E-07 | 2.62203E-08 |
| 18 | 0 | -2.17581E-05 | 2.53704E-07 | -1.16361E-08 | 1.12539E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.93 | mm | 0.0237 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 12.91 | mm | 0.0516 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 28.13 | mm | 0.113 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
