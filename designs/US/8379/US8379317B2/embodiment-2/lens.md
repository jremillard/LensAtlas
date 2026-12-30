# Zoom lens, 13 elements, 4.4072 to 38.5491 mm, f/2.67906 to 5.50315

- lens: US8379317B2/embodiment-2
- source: US8379317B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.4072 to 38.5491
- f_number: 2.67906 to 5.50315
- half_field_deg: 43.3093 to 5.6653
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 13 elements and 7 aspheric surfaces. The focal length is 4.4072 to 38.5491 mm at f/2.67906 to
5.50315, with a half field of 43.3093 to 5.6653 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 4.4072 | 2.67906 | 43.3093 | 0.2508 | 22.7508 | 3.5948 | 4.979291 |
| 2 | 13.0564 | 3.63814 | 16.8058 | 10.0642 | 6.634 | 5.8407 | 8.414132 |
| 3 | 38.5491 | 5.50315 | 5.6653 | 18.9272 | 0.5008 | 19.2513 | 5.547712 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.216 | 0.5 | 1.99 / 19 | element 1 |
| 2 | 18.18 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 18.18 | 3.218 | 1.883 / 40.8 | element 3 |
| 4 | 92.503 | d4 | air |  |
| 5 | 33.926 | 0.4 | 1.883 / 40.8 | element 4, asphere |
| 6 | 7.705 | 3.116 | air | asphere |
| 7 | -200 | 0.5 | 1.88237 / 40.8 | element 5 |
| 8 | 9.802 | 1.297 | air |  |
| 9 | 13.127 | 1.791 | 1.99 / 19 | element 6 |
| 10 | 55.264 | d10 | air |  |
| 11 | 7.746 | 1.537 | 1.84075 / 41.6 | element 7, asphere |
| 12 | 282.981 | 0.15 | air |  |
| 13 | 6.511 | 1.803 | 1.72141 / 51.5 | element 8 |
| 14 | -13.245 | 0.008 | 1.56732 / 42.8 | element 9 |
| 15 | -13.245 | 0.3 | 1.91333 / 30.2 | element 10 |
| 16 | 4.606 | 1.442 | air |  |
| 17 | infinity | 1.704 | air | stop |
| 18 | -5.242 | 0.4 | 1.6077 / 47.8 | element 11, asphere |
| 19 | -8.587 | 0.1 | air | asphere |
| 20 | 17.822 | 1.501 | 1.487 / 82 | element 12 |
| 21 | -9.156 | d21 | air |  |
| 22 | 8.254 | 1.195 | 1.48714 / 82 | element 13, asphere |
| 23 | 16.352 | d23 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.81259E-04 | 6.1776E-06 | -7.73502E-08 | 3.26589E-10 |
| 6 | 0 | -3.15341E-04 | -5.45723E-06 | 2.18153E-07 | -5.06461E-09 |
| 11 | 0 | -3.66737E-05 | -6.96061E-06 | 6.76429E-07 | -2.83645E-08 |
| 18 | 0 | 5.69582E-03 | -1.65211E-04 | -3.59569E-06 | 4.26675E-08 |
| 19 | 0 | 5.13051E-03 | -1.88291E-04 | 0 | 0 |
| 22 | 0 | -5.79573E-04 | 2.86286E-05 | -7.17748E-07 | 0 |
| 23 | 0 | -5.45657E-04 | 3.58017E-05 | -8.85125E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4072 | mm | 0.0176 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.97926 | mm | 0.0199 | printed | lens table of Embodiment 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 43.3094 deg, position 1 | 3.56 | mm | 0.0712 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 13.0564 | mm | 0.0522 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 8.41408 | mm | 0.0337 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 38.5491 | mm | 0.154 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.54771 | mm | 0.0222 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
