# Zoom lens, 10 elements, 39 to 130 mm, f/4 to 8.5

- lens: US5838500A/embodiment-4
- source: US5838500A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 130
- f_number: 4 to 8.5
- half_field_deg: 28.3 to 9.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "High-powered zoom lens system".
It has 10 elements and 2 aspheric surfaces. The focal length is 39 to 130 mm at f/4 to 8.5, with a
half field of 28.3 to 9.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d19 |
|---|---|---|---|---|---|---|
| 1 | 39 | 4 | 28.3 | 2.61 | 14.1 | 9.015453 |
| 2 | 70 | 5.8 | 16.7 | 10 | 6.71 | 30.397885 |
| 3 | 130 | 8.5 | 9.3 | 15.08 | 1.63 | 70.742912 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -34.111 | 1.39 | 1.84666 / 23.8 | element 1 |
| 2 | -44.661 | 0.1 | air |  |
| 3 | 43.033 | 3.33 | 1.48749 / 70.2 | element 2 |
| 4 | -55.738 | d4 | air |  |
| 5 | -16.794 | 1.39 | 1.7725 / 49.6 | element 3 |
| 6 | 19.932 | 2.53 | 1.80518 / 25.4 | element 4 |
| 7 | 45.311 | 0.2 | air |  |
| 8 | 21.168 | 1.39 | 1.69895 / 30.1 | element 5 |
| 9 | 12.359 | 4.58 | 1.58913 / 61.2 | element 6 |
| 10 | -59.461 | 0.2 | air |  |
| 11 | 47.329 | 3.46 | 1.5924 / 68.3 | element 7 |
| 12 | -19.305 | 0.96 | air | asphere |
| 13 | infinity | d13 | air | stop in the patent, stop |
| 14 | -139.171 | 2.56 | 1.58547 / 29.9 | 13 in the patent, element 8, asphere |
| 15 | -39.233 | 4.64 | air | 14 in the patent |
| 16 | -12.929 | 1.49 | 1.7725 / 49.6 | 15 in the patent, element 9 |
| 17 | 109.653 | 0.3 | air | 16 in the patent |
| 18 | 233.843 | 1.98 | 1.80518 / 25.4 | 17 in the patent, element 10 |
| 19 | -137.665 | d19 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 5.1546E-05 | 5.1059E-08 | -3.494E-10 | 0 |
| 14 | 0 | 4.7362E-05 | 1.1196E-08 | 1.1062E-09 | -2.8054E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.05 | mm | 0.0362 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.47 | mm | 0.122 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 130 | mm | 0.52 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 70.92 | mm | 0.284 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
