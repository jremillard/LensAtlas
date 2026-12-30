# Zoom lens, 9 elements, 28.5 to 170.09 mm, f/5.5 to 12.7

- lens: US6829106B2/embodiment-2
- source: US6829106B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.5 to 170.09
- f_number: 5.5 to 12.7
- half_field_deg: 35.9 to 7.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "High zoom-ratio zoom lens system". It has 9
elements and 4 aspheric surfaces. The focal length is 28.5 to 170.09 mm at f/5.5 to 12.7, with a
half field of 35.9 to 7.2 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5 behind surface 13, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 28.5 | 5.5 | 35.9 | 2.4 | 2.8 | 12.27 | 8.28559 |
| 2 | 70.55 | 11.5 | 17.2 | 3.68 | 2.8 | 3.57 | 48.43616 |
| 3 | 108.02 | 9.2 | 11 | 16.96 | 0.2 | 4.04 | 48.569395 |
| 4 | 170.09 | 12.7 | 7.2 | 17.45 | 0.2 | 1.74 | 87.128946 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.583 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | -35.184 | 0.1 | air |  |
| 3 | 31.862 | 3 | 1.48749 / 70.2 | element 2 |
| 4 | -55.024 | d4 | air |  |
| 5 | -13.83 | 0.8 | 1.804 / 46.6 | element 3, asphere |
| 6 | 12.934 | 0.18 | air |  |
| 7 | 14.339 | 2.04 | 1.84666 / 23.8 | element 4 |
| 8 | 73.745 | d8 | air |  |
| 9 | 12.207 | 1 | 1.84666 / 23.8 | element 5 |
| 10 | 8.628 | 3.3 | 1.48749 / 70.2 | element 6 |
| 11 | -32.512 | 0.11 | air | asphere |
| 12 | 25.232 | 2.44 | 1.48749 / 70.2 | element 7 |
| 13 | -21.877 | d13 | air |  |
| 14 | -68.065 | 3.2 | 1.68893 / 31.1 | element 8, asphere |
| 15 | -19.511 | 2.93 | air | asphere |
| 16 | -9.342 | 1.4 | 1.72916 / 54.7 | element 9 |
| 17 | 423.563 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 8.7485E-05 | 2.919E-07 | -1.8991E-09 |
| 11 | 0 | 1.0287E-04 | 8.4197E-07 | -7.4276E-09 |
| 14 | 0 | -2.1544E-05 | 2.2193E-06 | 3.806E-09 |
| 15 | 0 | -7.7313E-05 | 1.5898E-06 | 5.8433E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.5 | mm | 0.114 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.29 | mm | 0.0332 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 70.55 | mm | 0.282 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.48 | mm | 0.194 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 108.02 | mm | 0.432 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 48.57 | mm | 0.194 | printed | lens table of Embodiment 2 in text.md |
| f_4 | focal length | position 4 | 170.09 | mm | 0.68 | printed | lens table of Embodiment 2 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 87.09 | mm | 0.348 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
