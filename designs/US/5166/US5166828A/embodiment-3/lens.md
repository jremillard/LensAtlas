# Zoom lens, 10 elements, 39.33 to 101.33 mm, f/3.6 to 8.1

- lens: US5166828A/embodiment-3
- source: US5166828A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 101.33
- f_number: 3.6 to 8.1
- half_field_deg: 28.8 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 10 elements and
one aspheric surface. The focal length is 39.33 to 101.33 mm at f/3.6 to 8.1, with a half field of
28.8 to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 39.33 | 3.6 | 28.8 | 4.779 | 13.561 | 7.480754 |
| 2 | 63.13 | 5.4 | 18.9 | 11.335 | 7.005 | 26.149243 |
| 3 | 101.33 | 8.1 | 12.05 | 15.876 | 2.464 | 55.704154 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.816 | 1.1 | 1.834 / 37.16 | element 1 |
| 2 | 16.008 | 0.5 | air |  |
| 3 | 14.161 | 2.56 | 1.48749 / 70.2 | element 2 |
| 4 | 30.387 | d4 | air |  |
| 5 | infinity | 2 | air | stop |
| 6 | -15.345 | 0.86 | 1.6516 / 58.52 | element 3 |
| 7 | -78.019 | 0.15 | air |  |
| 8 | 15.513 | 3.25 | 1.6727 / 32.1 | element 4 |
| 9 | 16.02 | 1.05 | air |  |
| 10 | 103.135 | 1.89 | 1.60311 / 60.7 | element 5 |
| 11 | -41.578 | 0.2 | air | asphere |
| 12 | 50.563 | 1 | 1.7552 / 27.51 | element 6 |
| 13 | 20.015 | 4.17 | 1.6516 / 58.52 | element 7 |
| 14 | -20.641 | d14 | air |  |
| 15 | -22.561 | 2.37 | 1.84666 / 23.78 | element 8 |
| 16 | -17.246 | 0.15 | air |  |
| 17 | -21.615 | 1.51 | 1.6516 / 58.52 | element 9 |
| 18 | -540.923 | 2.44 | air |  |
| 19 | -33.431 | 1.76 | 1.6516 / 58.52 | element 10 |
| 20 | 676.266 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 5.4771E-05 | 1.0616E-07 | 1.5501E-08 | -1.8456E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.48 | mm | 0.0299 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 63.13 | mm | 0.253 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.15 | mm | 0.105 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 101.33 | mm | 0.405 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 55.7 | mm | 0.223 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
