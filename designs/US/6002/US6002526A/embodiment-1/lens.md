# Zoom lens, 8 elements, 39.1 to 178 mm, f/4.12 to 9.5

- lens: US6002526A/embodiment-1
- source: US6002526A
- example: Embodiment 1, in text.md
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

| position | focal length | F-number | half field (deg) | d4 | d8 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 39.1 | 4.12 | not given | 2.742 | 8.3 | 23.394 | 7.49154 |
| 2 | 87.3 | 7 | not given | 18.742 | 5.723 | 10.744 | 37.716051 |
| 3 | 178 | 9.5 | not given | 37.742 | 0.489 | 2.5 | 73.177448 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.742 | 1.6 | 1.84666 / 23.82 | element 1 |
| 2 | 24.282 | 0.5 | air | asphere |
| 3 | 27.548 | 5 | 1.5168 / 64.2 | element 2 |
| 4 | 490.045 | d4 | air |  |
| 5 | -50.651 | 1.4 | 1.807 / 39.79 | element 3, asphere |
| 6 | 13.245 | 0.5 | air |  |
| 7 | 13.812 | 4.5 | 1.78472 / 25.75 | element 4 |
| 8 | 145.647 | d8 | air | asphere |
| 9 | infinity | 11 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.2 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 24.201 | 1.735 | 1.84666 / 23.82 | element 5 |
| 13 | 14.492 | 0.3 | air |  |
| 14 | 14.66 | 4.7 | 1.51728 / 69.43 | element 6 |
| 15 | -20.5 | 0.2 | air | asphere |
| 16 | infinity | d16 | air |  |
| 17 | -52.987 | 4.1 | 1.84666 / 23.82 | element 7, asphere |
| 18 | -23.222 | 3.3 | air | asphere |
| 19 | -13.947 | 1.302 | 1.744 / 44.93 | element 8 |
| 20 | 212.239 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -8.5013E-07 | 3.2298E-09 | -5.4523E-11 | 2.7043E-13 | -5.6376E-16 |
| 5 | 0 | 1.8895E-05 | 4.8637E-08 | 1.3779E-10 | -1.8314E-12 | -2.7882E-15 |
| 8 | 0 | 3.3176E-05 | 5.3118E-08 | 2.8185E-09 | -1.0321E-11 | -7.5073E-14 |
| 15 | 0 | 9.5143E-06 | 5.331E-07 | -1.6704E-08 | 2.3059E-10 | -2.6914E-14 |
| 17 | 0 | 2.8288E-09 | -5.6729E-08 | 4.9027E-09 | -2.6465E-11 | -8.4998E-15 |
| 18 | 0 | -1.9642E-05 | -1.292E-07 | 2.7558E-09 | 6.7847E-12 | -1.4025E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 87.3 | mm | 0.349 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 178 | mm | 0.712 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
