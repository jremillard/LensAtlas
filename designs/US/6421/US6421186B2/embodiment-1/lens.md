# Zoom lens, 8 elements, 39 to 135 mm, f/5.3 to 12.5

- lens: US6421186B2/embodiment-1
- source: US6421186B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 135
- f_number: 5.3 to 12.5
- half_field_deg: 28.3 to 9.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 8
elements and 2 aspheric surfaces. The focal length is 39 to 135 mm at f/5.3 to 12.5, with a half
field of 28.3 to 9.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 39 | 5.3 | 28.3 | 4.06 | 11.6 | 10.742825 |
| 2 | 70 | 6.9 | 16.9 | 3.6 | 5.62 | 35.439607 |
| 3 | 135 | 12.5 | 9.1 | 3.14 | 1.99 | 86.877288 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.813 | 2.3 | 1.48 / 70 | element 1 |
| 2 | -593.823 | 0.93 | air |  |
| 3 | -18.11 | 1.2 | 1.64757 / 38.9 | element 2 |
| 4 | 75.529 | 2.06 | 1.68893 / 31.1 | element 3 |
| 5 | -385.488 | d5 | air | asphere |
| 6 | -1535.221 | 2.62 | 1.48749 / 70.2 | element 4 |
| 7 | -24.075 | 0.1 | air |  |
| 8 | 38.413 | 3.26 | 1.52882 / 57.7 | element 5 |
| 9 | -10.631 | 1.1 | 1.81612 / 44.4 | element 6 |
| 10 | -19.305 | 1 | air |  |
| 11 | infinity | d11 | air | stop in the patent, stop |
| 12 | -56.547 | 2.53 | 1.58547 / 29.9 | 11 in the patent, element 7, asphere |
| 13 | -21.271 | 3.45 | air | 12 in the patent |
| 14 | -10.106 | 1.4 | 1.775 / 49.7 | 13 in the patent, element 8 |
| 15 | -102.555 | d15 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -1.848E-05 | -4.397E-08 | 0 |
| 12 | 0 | 7.054E-05 | 3.686E-07 | 2.59E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.73 | mm | 0.0429 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 35.41 | mm | 0.142 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 135 | mm | 0.54 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 86.88 | mm | 0.348 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
