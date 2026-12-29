# Zoom lens, 9 elements, 29 to 115 mm, f/3.8 to 12.5

- lens: US6433939B1/embodiment-1-lens-table-3
- source: US6433939B1
- example: Embodiment 1 lens table 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 115
- f_number: 3.8 to 12.5
- half_field_deg: 36.3 to 10.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 9
elements and 2 aspheric surfaces. The focal length is 29 to 115 mm at f/3.8 to 12.5, with a half
field of 36.3 to 10.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 29 | 3.8 | 36.3 | 2.29 | 12.99 | 8.283446 |
| 2 | 50 | 6 | 22.9 | 9.57 | 7.09 | 26.666481 |
| 3 | 115 | 12.5 | 10.5 | 21.65 | 2.09 | 78.840189 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -65.341 | 1.5 | 1.846 / 23.8 | element 1 |
| 2 | -131.137 | 0.1 | air |  |
| 3 | 216.503 | 2.4 | 1.6 / 53.2 | element 2 |
| 4 | -57.771 | d4 | air |  |
| 5 | -18.868 | 1.6 | 1.83481 / 42.7 | element 3 |
| 6 | 13.015 | 4.88 | 1.80168 / 25.6 | element 4 |
| 7 | -99.32 | 0.35 | air |  |
| 8 | 19.929 | 4.13 | 1.48749 / 70.2 | element 5 |
| 9 | -11.188 | 2 | 1.84666 / 23.8 | element 6 |
| 10 | -59.256 | 1.18 | air |  |
| 11 | 51.75 | 2.83 | 1.73077 / 40.5 | element 7 |
| 12 | -16.95 | d12 | air | asphere |
| 13 | -69.112 | 2.83 | 1.58547 / 29.9 | element 8, asphere |
| 14 | -25.019 | 3.99 | air |  |
| 15 | -10.896 | 1.4 | 1.69 / 56.3 | element 9 |
| 16 | 185.421 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 5.762E-05 | -7.034E-08 | 1.383E-09 |
| 13 | 0 | 5.74E-05 | -4.367E-08 | 3.292E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.27 | mm | 0.0331 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.63 | mm | 0.107 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| f_3 | focal length | position 3 | 115 | mm | 0.46 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 78.74 | mm | 0.315 | printed | lens table of Embodiment 1 lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
