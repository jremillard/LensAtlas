# Zoom lens, 6 elements, 102 to 195 mm, f/4.6 to 5.8

- lens: US5786944A/embodiment-3
- source: US5786944A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102 to 195
- f_number: 4.6 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 4
aspheric surfaces. The focal length is 102 to 195 mm at f/4.6 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 102 | 4.6 | not given | 14.038 | 1 | 22.685 | 35.420254 |
| 2 | 140 | 5.8 | not given | 24.559 | 1 | 12.137 | 63.92522 |
| 3 | 195 | 5.8 | not given | 33.206 | 1 | 3.2 | 104.519294 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -180.196 | 2 | 1.74 / 28.26 | element 1 |
| 2 | -2424.653 | 0.971 | air |  |
| 3 | 45.563 | 5 | 1.48749 / 70.44 | element 2 |
| 4 | -1544.616 | d4 | air |  |
| 5 | 28.165 | 5 | 1.71736 / 29.42 | element 3, asphere |
| 6 | 20.971 | 4.934 | air | asphere |
| 7 | -111.559 | 9.779 | 1.48749 / 70.44 | element 4 |
| 8 | -22.776 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -32.151 | 3 | 1.7552 / 27.51 | element 5, asphere |
| 11 | -24.537 | 2.5 | air | asphere |
| 12 | -23.781 | 1 | 1.72 / 50.31 | element 6 |
| 13 | -139.601 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0 | 0 | -2.6619E-05 | 0 | -1.0232E-07 | 0 | 3.3201E-10 | 0 | -3.9994E-12 | 0 | 1.2569E-14 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | -2.7935E-05 | 0 | -1.3216E-07 | 0 | 2.9134E-10 | 0 | -4.9551E-12 | 0 | 2.2885E-14 | 0 | 8.0357E-20 | 0 | 1.7989E-21 |
| 10 | 0 | -8.0386E-05 | 2.6488E-05 | -2.8564E-06 | 1.3032E-07 | -1.5229E-10 | -6.3617E-10 | -1.6606E-12 | -1.8394E-12 | 7.7273E-15 | 1.159E-14 | 1.4722E-19 | 7.8203E-20 | 6.1697E-21 | 3.5458E-22 |
| 11 | 0 | -7.2161E-05 | 1.6403E-05 | -1.0134E-06 | -1.6807E-08 | 4.2257E-10 | -3.2178E-10 | -8.1465E-13 | -4.5572E-13 | 2.9893E-14 | 2.2254E-15 | -3.8277E-19 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102 | mm | 0.408 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 140 | mm | 0.56 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
