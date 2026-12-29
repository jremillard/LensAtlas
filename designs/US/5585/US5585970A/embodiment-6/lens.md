# Zoom lens, 12 elements, 24.696 to 101.857 mm, f/3.6 to 5.75

- lens: US5585970A/embodiment-6
- source: US5585970A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.696 to 101.857
- f_number: 3.6 to 5.75
- half_field_deg: 42.6 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with high zoom ratio". It has 12
elements and 2 aspheric surfaces. The focal length is 24.696 to 101.857 mm at f/3.6 to 5.75, with a
half field of 42.6 to 11.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 24.6961 | 3.6 | 42.6 | 54.1778 | 2.5 | 14.9439 | 38.09011 |
| 2 | 48.9889 | not given | not given | 18.164 | 7.3623 | 8.3828 | 55.79674 |
| 3 | 101.8571 | 5.75 | 11.9 | 2 | 10.5888 | 2 | 100.0877 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 309.7833 | 2 | 1.835 / 42.97 | element 1 |
| 2 | 26.6425 | 6.7487 | air |  |
| 3 | 71.7975 | 2 | 1.48749 / 70.45 | element 2, asphere |
| 4 | 27.583 | 6.9066 | 1.84666 / 23.83 | element 3 |
| 5 | 48.3051 | d5 | air |  |
| 6 | 29.5142 | 1.1 | 1.84666 / 23.83 | element 4 |
| 7 | 20.087 | 5.9407 | 1.48749 / 70.45 | element 5 |
| 8 | -736.3842 | 0.1 | air |  |
| 9 | 43.7188 | 3.309 | 1.5168 / 64.2 | element 6 |
| 10 | 745.4483 | 0.1 | air |  |
| 11 | 32.9068 | 3.6236 | 1.48749 / 70.45 | element 7 |
| 12 | 191.0314 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | -55.8199 | 3.0283 | 1.80518 / 25.46 | element 8 |
| 15 | -21.9569 | 1 | 1.50137 / 56.27 | element 9 |
| 16 | 447.9461 | 0.6896 | air |  |
| 17 | -93.6497 | 1.1 | 1.81584 / 46.54 | element 10 |
| 18 | 62.4718 | d18 | air |  |
| 19 | 101.1392 | 1.2 | 1.84666 / 23.83 | element 11, asphere |
| 20 | 29.7281 | 5.0317 | 1.788 / 47.5 | element 12 |
| 21 | -110.178 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 4.748E-06 | 1.037E-08 | -1.861E-11 | 3.579E-14 |
| 19 | 0 | -1.022E-05 | -1.679E-08 | 1.558E-11 | -1.542E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.6961 | mm | 0.0988 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 48.9889 | mm | 0.196 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 101.8571 | mm | 0.407 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.0902 | mm | 0.152 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 55.7969 | mm | 0.223 | printed | lens table of Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 100.088 | mm | 0.4 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
