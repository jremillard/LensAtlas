# Zoom lens, 7 elements, 6.42 to 18.49 mm, f/1.87 to 3.42

- lens: US7522347B2/embodiment-5
- source: US7522347B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.42 to 18.49
- f_number: 1.87 to 3.42
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and electronic imaging
apparatus using the same". It has 7 elements and 7 aspheric surfaces. The focal length is 6.42 to
18.49 mm at f/1.87 to 3.42. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.6.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d13 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.42 | 1.8685 | not given | 14.46707 | 2.2 | 2.41629 | 3.12835 | 0.50012 |
| 2 | 11.0103 | 2.4621 | not given | 7.07125 | 6.43367 | 2.29056 | 2.29609 | 0.50001 |
| 3 | 18.48958 | 3.4244 | not given | 2.86615 | 10.48474 | 3.84331 | 1.6 | 0.4995 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.957 | 0.8 | 1.52542 / 55.78 | element 1, asphere |
| 2 | 10.4409 | 0.7032 | 1.63494 / 23.22 | element 2 |
| 3 | 22.2162 | d3 | air | asphere |
| 4 | infinity | 0.3 | air | stop |
| 5 | 8.6298 | 1.8448 | 1.83481 / 42.71 | element 3, asphere |
| 6 | -26.5988 | 0.0791 | air | asphere |
| 7 | 7.1432 | 1.7812 | 1.83481 / 42.71 | element 4, asphere |
| 8 | -239.3124 | 0.4 | 1.8081 / 22.76 | element 5 |
| 9 | 3.9396 | d9 | air |  |
| 10 | -42.3355 | 0.5 | 1.52542 / 55.78 | element 6, asphere |
| 11 | 19.6055 | d11 | air |  |
| 12 | 64.2346 | 1.38 | 1.83481 / 42.71 | element 7, asphere |
| 13 | -9.6 | d13 | air |  |
| 14 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -3.9537 | 0 | 2.4737E-06 | -3.9226E-08 | 0 |
| 3 | -0.9087 | 7.1688E-05 | 3.7777E-06 | -4.977E-08 | 0 |
| 5 | -1.9337 | -3.4869E-04 | -2.2526E-05 | -5.7283E-08 | 0 |
| 6 | -5.9352 | -3.7375E-04 | -6.1314E-06 | -1.7507E-07 | 0 |
| 7 | 0.2051 | 8.5095E-05 | 1.8765E-05 | 4.8202E-07 | 1.0705E-08 |
| 10 | 43.0913 | -2.692E-04 | -1.0679E-05 | 1.0544E-06 | 0 |
| 12 | 0 | -4.1294E-04 | 3.6637E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.42 | mm | 0.0257 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 11.0103 | mm | 0.044 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 18.48958 | mm | 0.074 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints the height y07 = 2.52 mm at seven tenths of the largest image height.
