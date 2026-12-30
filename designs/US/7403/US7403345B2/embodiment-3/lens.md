# Zoom lens, 7 elements, 6.42 to 18.489 mm, f/1.88 to 3.44

- lens: US7403345B2/embodiment-3
- source: US7403345B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.42 to 18.489
- f_number: 1.88 to 3.44
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and electronic imaging
apparatus using the same". It has 7 elements and 7 aspheric surfaces. The focal length is 6.42 to
18.489 mm at f/1.88 to 3.44. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 4 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d13 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.41996 | 1.8794 | not given | 15.05021 | 2.00138 | 2.46286 | 3.37105 | 0.50001 |
| 2 | 11.01022 | 2.4961 | not given | 7.39373 | 6.40192 | 2.33064 | 2.42127 | 0.4999 |
| 3 | 18.48913 | 3.4414 | not given | 2.69994 | 11.09864 | 3.08616 | 1.6455 | 0.49994 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.9027 | 0.8 | 1.497 / 81.54 | element 1, asphere |
| 2 | 14.2424 | 0.3849 | 1.63494 / 23.22 | element 2 |
| 3 | 22.7579 | d3 | air | asphere |
| 4 | infinity | 0.3 | air | stop |
| 5 | 8.454 | 1.8463 | 1.83481 / 42.71 | element 3, asphere |
| 6 | -19.5689 | 0.0791 | air | asphere |
| 7 | 6.5193 | 1.7246 | 1.883 / 40.76 | element 4 |
| 8 | -3802.8463 | 0.15 | 1.83917 / 23.86 | element 5 |
| 9 | 3.3456 | d9 | air | asphere |
| 10 | -30.3101 | 0.5 | 1.73077 / 40.51 | element 6, asphere |
| 11 | 54.2118 | d11 | air |  |
| 12 | 85.0269 | 1.3296 | 1.883 / 40.76 | element 7, asphere |
| 13 | -9.6 | d13 | air |  |
| 14 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -2.5695 | 0 | 4.6879E-06 | -5.0343E-08 |
| 3 | -11.8389 | 1.11E-04 | 4.8835E-06 | -2.2353E-08 |
| 5 | -1.416 | -2.2154E-04 | 1.6991E-06 | 0 |
| 6 | -63.5361 | -2.0102E-04 | 2.9251E-06 | 0 |
| 9 | -0.1169 | -2.634E-03 | 1.0018E-04 | -1.8484E-05 |
| 10 | 0 | -3.8356E-04 | 7.5898E-06 | 0 |
| 12 | 0 | -3.1306E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.41996 | mm | 0.0257 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 11.01022 | mm | 0.044 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 18.48913 | mm | 0.074 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
