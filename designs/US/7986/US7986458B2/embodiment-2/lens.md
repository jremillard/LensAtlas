# Zoom lens, 14 elements, 1 to 10.921 mm, f/1.85 to 3.18

- lens: US7986458B2/embodiment-2
- source: US7986458B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10.921
- f_number: 1.85 to 3.18
- half_field_deg: 31.15 to 2.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 14
elements and 6 aspheric surfaces. The focal length is 1 to 10.921 mm at f/1.85 to 3.18, with a half
field of 31.15 to 2.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d16 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 31.15 | 0.133 | 3.928 | 0.987 | 0.206 | 0.153687 |
| 2 | 5.844 | not given | not given | 3.077 | 0.984 | 0.296 | 0.897 | 0.151521 |
| 3 | 10.921 | 3.18 | 2.9 | 3.827 | 0.234 | 0.783 | 0.41 | 0.153789 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.136 | 0.171 | 1.847 / 23.8 | element 1 |
| 2 | 4.899 | 0.604 | 1.697 / 55.5 | element 2 |
| 3 | -23.81 | 0.029 | air |  |
| 4 | 4.772 | 0.37 | 1.883 / 40.8 | element 3 |
| 5 | 16.287 | d5 | air |  |
| 6 | 16.287 | 0.114 | 1.851 / 40.1 | element 4 |
| 7 | 1.607 | 0.374 | air | asphere |
| 8 | -1.958 | 0.095 | 1.806 / 40.7 | element 5 |
| 9 | 1.539 | 0.32 | 1.923 / 20.9 | element 6 |
| 10 | -36.839 | d10 | air |  |
| 11 | infinity | 0.301 | air | stop |
| 12 | 3.271 | 0.414 | 1.583 / 59.5 | element 7, asphere |
| 13 | -6.445 | d13 | air | asphere |
| 14 | 2.464 | 0.1 | 1.923 / 20.9 | element 8 |
| 15 | 1.589 | 0.514 | 1.592 / 67.1 | element 9 |
| 16 | -4.282 | d16 | air | asphere |
| 17 | -19.482 | 0.286 | 1.946 / 18 | element 10 |
| 18 | -1.826 | 0.095 | 1.847 / 23.8 | element 11 |
| 19 | 5.952 | 0.133 | 1.851 / 40.1 | element 12 |
| 20 | 1.901 | 0.762 | air | asphere |
| 21 | 3.562 | 0.571 | 1.694 / 53.2 | element 13, asphere |
| 22 | -2.229 | 0.105 | 1.847 / 23.8 | element 14 |
| 23 | -3.586 | 1.299 | air |  |
| 24 | infinity | 0.313 | 1.517 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 2.902E-03 | 1.274E-02 | 0 |
| 12 | 0 | -8.466E-03 | 1.204E-03 | -1.328E-03 |
| 13 | 0 | 7.066E-03 | 1.354E-03 | -1.378E-03 |
| 16 | 0 | 1.218E-02 | -2.265E-03 | 0 |
| 20 | 0 | -6.474E-03 | 4.137E-03 | 3.286E-03 |
| 21 | 0 | -1.442E-02 | -1.006E-03 | 3.559E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 5.844 | mm | 0.0234 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 10.921 | mm | 0.0437 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
