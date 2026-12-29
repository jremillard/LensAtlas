# Zoom lens, 8 elements, 39.1 to 178 mm, f/4.12 to 9.5

- lens: US6002526A/embodiment-2
- source: US6002526A
- example: Embodiment 2, in text.md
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
| 1 | 39.1 | 4.12 | not given | 2.742 | 8.6 | 23.544 | 7.415826 |
| 2 | 87.3 | 7 | not given | 18.742 | 6.206 | 10.823 | 37.529556 |
| 3 | 178 | 9.5 | not given | 37.742 | 1.452 | 2.5 | 72.613882 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.78 | 1.8 | 1.84666 / 23.82 | element 1 |
| 2 | 24.351 | 0.5 | air | asphere |
| 3 | 27.548 | 5 | 1.5168 / 64.2 | element 2 |
| 4 | 451.955 | d4 | air |  |
| 5 | -52.414 | 1.4 | 1.807 / 39.79 | element 3, asphere |
| 6 | 13.245 | 0.5 | air |  |
| 7 | 13.812 | 4.6 | 1.78472 / 25.75 | element 4 |
| 8 | 124.047 | d8 | air | asphere |
| 9 | infinity | 11 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.4 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 23.498 | 1.735 | 1.84666 / 23.82 | element 5 |
| 13 | 14.305 | 0.3 | air |  |
| 14 | 14.576 | 4.7 | 1.51728 / 69.43 | element 6 |
| 15 | -20.905 | 0.2 | air | asphere |
| 16 | infinity | d16 | air |  |
| 17 | -57.077 | 4.3 | 1.84666 / 23.82 | element 7, asphere |
| 18 | -23.984 | 3.3 | air | asphere |
| 19 | -14.043 | 1.302 | 1.744 / 44.93 | element 8 |
| 20 | 198.656 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -8.8023E-07 | 5.1386E-09 | -8.1296E-11 | 4.4096E-13 | -9.466E-16 |
| 5 | 0 | 1.7967E-05 | 5.8381E-08 | 6.6235E-12 | -1.2325E-12 | -2.7882E-15 |
| 8 | 0 | 3.1483E-05 | 8.1801E-08 | 2.4816E-09 | -1.1818E-11 | -4.7581E-14 |
| 15 | 0 | 9.4165E-06 | 4.9688E-07 | -1.6717E-08 | 2.3099E-10 | -2.4779E-14 |
| 17 | 0 | 6.8475E-07 | -7.1551E-08 | 4.7575E-09 | -2.6013E-11 | -3.5515E-15 |
| 18 | 0 | -1.9289E-05 | -1.4117E-07 | 2.5896E-09 | 7.1357E-12 | -1.3396E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 87.3 | mm | 0.349 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 178 | mm | 0.712 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
