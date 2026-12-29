# Zoom lens, 10 elements, 36.04 to 68 mm, f/2.8 to 3.9

- lens: US5559636A/embodiment-1
- source: US5559636A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.04 to 68
- f_number: 2.8 to 3.9
- half_field_deg: 31.1 to 17.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 10
elements and one aspheric surface. The focal length is 36.04 to 68 mm at f/2.8 to 3.9, with a half
field of 31.1 to 17.4 degrees. The table gives 3 positions.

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
| 1 | 36.04 | 2.8 | 31.1 | 3.49 | 9.51 | 8.486953 |
| 2 | 50 | 3.5 | 23.1 | 5.34 | 5.01 | 19.709522 |
| 3 | 68 | 3.9 | 17.4 | 7.25 | 1.72 | 33.650176 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -36.824 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | -97.34 | 0.1 | air |  |
| 3 | 47.242 | 4.39 | 1.7725 / 49.6 | element 2 |
| 4 | -51.27 | d4 | air |  |
| 5 | -23.13 | 1.2 | 1.83481 / 42.7 | element 3 |
| 6 | 32.779 | 4.37 | 1.80518 / 25.4 | element 4 |
| 7 | -114.808 | 4.01 | air |  |
| 8 | 28.725 | 6.7 | 1.48749 / 70.2 | element 5 |
| 9 | -14.66 | 1.5 | 1.80518 / 25.4 | element 6 |
| 10 | -22.266 | 0.11 | air |  |
| 11 | 86.688 | 3 | 1.58913 / 61.2 | element 7 |
| 12 | -56.827 | 1 | air | asphere |
| 13 | infinity | d13 | air | stop in the patent, stop |
| 14 | -49.559 | 3.42 | 1.80518 / 25.4 | 13 in the patent, element 8 |
| 15 | -24.843 | 1.84 | air | 14 in the patent |
| 16 | -35.835 | 1.3 | 1.834 / 37.2 | 15 in the patent, element 9 |
| 17 | -217.047 | 3.24 | air | 16 in the patent |
| 18 | -17.882 | 1.4 | 1.7725 / 49.6 | 17 in the patent, element 10 |
| 19 | -481.791 | d19 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 1.914E-05 | 1.2126E-08 | 7.1842E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.04 | mm | 0.144 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.49 | mm | 0.034 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.73 | mm | 0.0789 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 33.63 | mm | 0.135 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
