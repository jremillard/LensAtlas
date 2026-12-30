# Zoom lens, 14 elements, 22.6 to 80.7 mm, f/3.57 to 4.63

- lens: US6285502B1/embodiment-18
- source: US6285502B1
- example: Embodiment 18, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.6 to 80.7
- f_number: 3.57 to 4.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system having an image blur compensation
function". It has 14 elements and 3 aspheric surfaces. The focal length is 22.6 to 80.7 mm at f/3.57
to 4.63. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 22.6 | 3.57 | not given | 1.696 | 9.368 | 7.384 | 31.83028 |
| 2 | 47.2 | 4.38 | not given | 13.804 | 4.115 | 3.742 | 45.0282 |
| 3 | 80.7 | 4.63 | not given | 21.178 | 1.069 | 2.663 | 55.8386 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 701.858 | 1.339 | 1.84666 / 23.78 | element 1 |
| 2 | 50.822 | 6.3 | 1.61272 / 58.75 | element 2 |
| 3 | -142.661 | 0.118 | air |  |
| 4 | 33.789 | 3.937 | 1.834 / 37.17 | element 3 |
| 5 | 86.386 | d5 | air |  |
| 6 | 39.339 | 1.102 | 1.834 / 37.17 | element 4 |
| 7 | 11.226 | 4.804 | air |  |
| 8 | -26.223 | 2.126 | 1.78472 / 25.68 | element 5 |
| 9 | -15.872 | 1.024 | 1.7725 / 49.6 | element 6 |
| 10 | 41.165 | 0.118 | air |  |
| 11 | 22.587 | 3.071 | 1.78472 / 25.68 | element 7 |
| 12 | -27.632 | 1.102 | air |  |
| 13 | -18.584 | 1.024 | 1.81554 / 44.36 | element 8 |
| 14 | 321.763 | d14 | air |  |
| 15 | infinity | 1.496 | air | stop |
| 16 | 29.194 | 3.465 | 1.618 / 63.39 | element 9 |
| 17 | -40.669 | 0.079 | air |  |
| 18 | 27.739 | 5.591 | 1.56873 / 63.16 | element 10 |
| 19 | -14.928 | 1.181 | 1.834 / 37.17 | element 11 |
| 20 | 102.907 | d20 | air |  |
| 21 | 24.467 | 2.362 | 1.5817 / 69.75 | element 12 |
| 22 | -59.882 | 0.354 | air | asphere |
| 23 | -59.882 | 1.575 | 1.7545 / 51.57 | element 13, asphere |
| 24 | -27.635 | 2.756 | air |  |
| 25 | -86.973 | 1.488 | 1.745 / 34.96 | element 14, asphere |
| 26 | 34.087 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 22 | 0 | 2.7748E-05 | 0 | 0 | 0 | 0 |
| 23 | 0 | 2.5095E-05 | 0 | 0 | 0 | 0 |
| 25 | 0 | -7.6769E-05 | -2.1795E-07 | 5.7736E-10 | -5.2121E-12 | 2.7373E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.6 | mm | 0.0904 | printed | lens table of Embodiment 18 in text.md |
| f_2 | focal length | position 2 | 47.2 | mm | 0.189 | printed | lens table of Embodiment 18 in text.md |
| f_3 | focal length | position 3 | 80.7 | mm | 0.323 | printed | lens table of Embodiment 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 46.8926), `f_3`
  (calculated 79.6107). The printed spaces are rounded, and the values change quickly with them.
- Corrected on 2026-12-30: the radius of surface 12 is -27.632; the patent prints -27.362.
  US6266189B1 prints the same lens with -27.632. Only then do the printed focal lengths 47.2 and
  80.7 come out (47.24 and 80.69 instead of 46.89 and 79.61).
