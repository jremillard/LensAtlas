# Zoom lens, 12 elements, 1 to 14.1 mm, f/2.87 to 4.57

- lens: US7742231B2/embodiment-1
- source: US7742231B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 1 to 14.1
- f_number: 2.87 to 4.57
- half_field_deg: 35.65 to 2.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 12
elements and 3 aspheric surfaces. The focal length is 1 to 14.1 mm at f/2.87 to 4.57, with a half
field of 35.65 to 2.69 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d15 | d18 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.87 | 35.645 | 0.1678 | 4.0083 | 1.5177 | 1.9383 | 0.2797 | 0.174278 |
| 2 | 3.01 | 3.39 | 12.2 | 2.8643 | 1.6946 | 1.1371 | 1.3766 | 1.7783 | 0.174609 |
| 3 | 7.25 | 3.8 | 5.19 | 4.4582 | 0.6643 | 0.9978 | 1.5101 | 2.5404 | 0.174791 |
| 4 | 14.1 | 4.57 | 2.685 | 5.2298 | 0.4848 | 0.2238 | 2.2643 | 2.6895 | 0.173921 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.8755 | 0.27 | 1.90366 / 31.32 | element 1 |
| 2 | 6.098 | 1.063 | 1.497 / 81.6 | element 2 |
| 3 | -25.3794 | 0.037 | air |  |
| 4 | 5.6445 | 0.664 | 1.603 / 65.44 | element 3 |
| 5 | 33.0745 | d5 | air |  |
| 6 | 4.4007 | 0.131 | 1.755 / 52.32 | element 4 |
| 7 | 1.3753 | 0.714 | air |  |
| 8 | -2.0338 | 0.112 | 1.8042 / 46.5 | element 5 |
| 9 | 4.3617 | 0.186 | air |  |
| 10 | 4.4197 | 0.263 | 1.94596 / 17.99 | element 6 |
| 11 | -38.6035 | d11 | air | stop |
| 12 | infinity | d12 | air |  |
| 13 | 3.4753 | 0.541 | 1.6935 / 53.34 | element 7, asphere |
| 14 | -3.4928 | 0.112 | 1.84666 / 23.83 | element 8 |
| 15 | -7.7852 | d15 | air |  |
| 16 | -8.6037 | 0.338 | 1.58913 / 61.25 | element 9, asphere |
| 17 | -1.5317 | 0.075 | 1.90366 / 31.32 | element 10 |
| 18 | -2.3089 | d18 | air |  |
| 19 | 7.2565 | 0.093 | 1.834 / 37.36 | element 11, asphere |
| 20 | 2.797 | 0.653 | air |  |
| 21 | 2.5288 | 0.405 | 1.603 / 65.44 | element 12 |
| 22 | infinity | 0.093 | air |  |
| 23 | infinity | 1.679 | air |  |
| 24 | infinity | 0.149 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -6.53874E-03 | 2.1774E-03 | -2.74308E-03 | 1.46361E-03 |
| 16 | 0 | -6.50301E-03 | -1.52271E-02 | 2.6766E-02 | -1.5891E-02 |
| 19 | 0 | -7.6559E-03 | 1.69151E-02 | -2.65411E-02 | 1.48085E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.174 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 3.01 | mm | 0.012 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.174 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 7.25 | mm | 0.029 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.174 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |
| f_4 | focal length | position 4 | 14.1 | mm | 0.0564 | printed | lens table of Embodiment 1 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 0.174 | mm | 0.00705 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
