# Zoom lens, 8 elements, 39 to 200.59 mm, f/5 to 12.5

- lens: US6657792B2/embodiment-4
- source: US6657792B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 39 to 200.59
- f_number: 5 to 12.5
- half_field_deg: 28.2 to 6.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 8 elements and 3
aspheric surfaces. The focal length is 39 to 200.59 mm at f/5 to 12.5, with a half field of 28.2 to
6.1 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1 behind surface 10, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d10 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 39 | 5 | 28.2 | 2.5 | 4 | 16.15 | 9.478611 |
| 2 | 110.75 | 11.9 | 11 | 13.02 | 4 | 5.62 | 52.13607 |
| 3 | 110.75 | 8.8 | 10.7 | 13.05 | 0.5 | 9.09 | 40.80139 |
| 4 | 200.59 | 12.5 | 6.1 | 17.45 | 0.5 | 4.69 | 84.69714 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.981 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | -38.181 | 0.1 | air |  |
| 3 | 39.917 | 3 | 1.618 / 63.4 | element 2 |
| 4 | -50.453 | d4 | air |  |
| 5 | -27.082 | 1 | 1.804 / 46.6 | element 3 |
| 6 | 11.869 | 2.62 | 1.84666 / 23.8 | element 4 |
| 7 | 36.166 | d7 | air |  |
| 8 | 13.099 | 1 | 1.84666 / 23.8 | element 5 |
| 9 | 8.712 | 5.1 | 1.58913 / 61.2 | element 6 |
| 10 | -21.741 | d10 | air | asphere |
| 11 | 135.888 | 2.9 | 1.58547 / 29.9 | element 7, asphere |
| 12 | -39.004 | 3.47 | air | asphere |
| 13 | -10.128 | 1.5 | 1.72916 / 54.7 | element 8 |
| 14 | 266.244 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 7.7245E-05 | -2.1237E-07 | 0 |
| 11 | 0 | 3.9287E-05 | -1.141E-06 | 1.2382E-08 |
| 12 | 0 | -7.32E-05 | -7.7701E-07 | -6.145E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 110.75 | mm | 0.443 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 110.75 | mm | 0.443 | printed | lens table of Embodiment 4 in text.md |
| f_4 | focal length | position 4 | 200.59 | mm | 0.802 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.48 | mm | 0.0379 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52 | mm | 0.208 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40.72 | mm | 0.163 | printed | lens table of Embodiment 4 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 84.48 | mm | 0.338 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Zoom positions 2 and 3 have the same focal length. There the distance between the second and third
  lens group changes from the longer to the shorter value.
