# Zoom lens, 8 elements, 39.1 to 178 mm, f/4.12 to 9.5

- lens: US6002526A/embodiment-14
- source: US6002526A
- example: Embodiment 14, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 178
- f_number: 4.12 to 9.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 6
aspheric surfaces. The focal length is 39.1 to 178 mm at f/4.12 to 9.5. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 39.1 | 4.12 | not given | 2.742 | 9.1 | 24.47 | 3.2 | 7.080221 |
| 2 | 87.3 | 7 | not given | 16.742 | 6.998 | 10.857 | 3.7 | 39.29202 |
| 3 | 178 | 9.5 | not given | 33.742 | 0.481 | 2.5 | 4.1 | 77.755858 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.61 | 2 | 1.84666 / 23.82 | element 1 |
| 2 | 25.1 | 0.4 | air | asphere |
| 3 | 27.548 | 5 | 1.5168 / 64.2 | element 2 |
| 4 | 753.614 | d4 | air |  |
| 5 | -52.743 | 1.4 | 1.807 / 39.79 | element 3, asphere |
| 6 | 13.245 | 0.5 | air |  |
| 7 | 13.812 | 4.8 | 1.78472 / 25.75 | element 4 |
| 8 | 122.571 | d8 | air | asphere |
| 9 | infinity | 11 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.4 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 22.313 | 1 | 1.84666 / 23.82 | element 5 |
| 13 | 14.288 | 0.3 | air |  |
| 14 | 14.606 | 4.7 | 1.51728 / 69.43 | element 6 |
| 15 | -22.509 | 0.2 | air | asphere |
| 16 | infinity | d16 | air |  |
| 17 | -54.612 | 3.8 | 1.84666 / 23.82 | element 7, asphere |
| 18 | -25.402 | d18 | air | asphere |
| 19 | -14.306 | 1.302 | 1.744 / 44.93 | element 8 |
| 20 | 343.832 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -5.4576E-07 | 3.6121E-09 | -5.418E-11 | 2.8687E-13 | -6.1819E-16 |
| 5 | 0 | 1.5595E-05 | 1.0752E-07 | -6.2298E-10 | 1.3699E-12 | -2.7882E-15 |
| 8 | 0 | 2.6334E-05 | 1.6845E-07 | 1.4229E-09 | -1.6403E-11 | 4.0194E-14 |
| 15 | 0 | 8.9173E-06 | 4.9406E-07 | -1.7305E-08 | 2.2222E-10 | -9.1183E-14 |
| 17 | 0 | 1.6014E-06 | -1.4312E-07 | 4.6824E-09 | -2.5385E-11 | -2.8051E-14 |
| 18 | 0 | -1.6857E-05 | -1.2711E-07 | 2.1265E-09 | 4.1439E-12 | -1.2654E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Embodiment 14 in text.md |
| f_2 | focal length | position 2 | 87.3 | mm | 0.349 | printed | lens table of Embodiment 14 in text.md |
| f_3 | focal length | position 3 | 178 | mm | 0.712 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
