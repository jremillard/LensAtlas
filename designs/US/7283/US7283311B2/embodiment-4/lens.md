# Zoom lens, 16 elements, 16.48 to 131 mm, f/3.5 to 5.8

- lens: US7283311B2/embodiment-4
- source: US7283311B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 131
- f_number: 3.5 to 5.8
- half_field_deg: 41.7 to 6.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Wide-angle zoom lens system". It has 16 elements
and 3 aspheric surfaces. The focal length is 16.48 to 131 mm at f/3.5 to 5.8, with a half field of
41.7 to 6.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 15, at the distance s15 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | s15 | d23 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 3.5 | 41.7 | 2.2 | 27.12 | 26.02 | 4.25 | 39.43238 |
| 2 | 50 | 4.9 | 15.6 | 32.6 | 10.32 | 9.22 | 2.21 | 63.462741 |
| 3 | 131 | 5.8 | 6.1 | 60.96 | 3.06 | 1.96 | 1.49 | 76.47522 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 141.414 | 2.2 | 1.84666 / 23.8 | element 1 |
| 2 | 76.12 | 0.34 | air |  |
| 3 | 78.986 | 7.7 | 1.497 / 81.6 | element 2 |
| 4 | -8737.731 | 0.2 | air |  |
| 5 | 62.495 | 6.1 | 1.7725 / 49.6 | element 3 |
| 6 | 166.603 | d6 | air |  |
| 7 | 182.863 | 0.1 | 1.527 / 43.7 | element 4, asphere |
| 8 | 82.725 | 1.25 | 1.83481 / 42.7 | element 5 |
| 9 | 12.408 | 7.23 | air |  |
| 10 | -33.422 | 1.4 | 1.83481 / 42.7 | element 6 |
| 11 | 78.062 | 0.11 | air |  |
| 12 | 35.441 | 4.77 | 1.84666 / 23.8 | element 7 |
| 13 | -29.134 | 0.63 | air |  |
| 14 | -24.425 | 1.91 | 1.78049 / 43.3 | element 8 |
| 15 | -113.666 | d15 | air |  |
| 16 | 18.742 | 3.92 | 1.48749 / 70.2 | element 9 |
| 17 | -52.119 | 0.5 | air |  |
| 18 | 25.791 | 3.35 | 1.48751 / 70.2 | element 10, asphere |
| 19 | -27.003 | 1.2 | 1.834 / 42.7 | element 11 |
| 20 | 121.37 | 0.8 | air |  |
| 21 | -51.087 | 2.38 | 1.75795 / 29.9 | element 12 |
| 22 | -15.098 | 1 | 1.80399 / 39.8 | element 13 |
| 23 | 94.184 | d23 | air |  |
| 24 | 47.419 | 5.13 | 1.497 / 81.6 | element 14 |
| 25 | -22.856 | 0.5 | air |  |
| 26 | 712.144 | 2.26 | 1.58014 / 41.8 | element 15, asphere |
| 27 | -39.605 | 0 | air |  |
| 28 | -40.788 | 1 | 1.84699 / 23.8 | element 16 |
| 29 | -556.426 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 2.5348E-05 | -5.3825E-08 | 5.824E-11 |
| 18 | 0 | -1.806E-06 | 0 | 0 |
| 26 | 0 | -4.1047E-05 | -7.1683E-08 | -6.7512E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.44 | mm | 0.158 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 63.47 | mm | 0.254 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 76.49 | mm | 0.306 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent puts it 1.1 in front of surface 16.
