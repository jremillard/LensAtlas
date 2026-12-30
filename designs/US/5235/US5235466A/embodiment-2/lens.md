# Zoom lens, 10 elements, 6.161 to 60.2 mm, f/1.67 to 2.54

- lens: US5235466A/embodiment-2
- source: US5235466A
- example: Embodiment 2 (Table 6), in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 6.161 to 60.2
- f_number: 1.67 to 2.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens". It has 10
elements and 4 aspheric surfaces. The focal length is 6.161 to 60.2 mm at f/1.67 to 2.54. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2000 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of the object.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d18 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.161 | 1.67 | not given | 1 | 20.353 | 8.497 | 2.019 | 1.9381 |
| 2 | 31.693 | not given | not given | 15.02 | 6.333 | 3.353 | 7.163 | 1.9384 |
| 3 | 60.2 | 2.54 | not given | 18.762 | 2.591 | 6.782 | 3.734 | 1.9401 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.48 | 1 | 1.80518 / 25.4 | element 1 |
| 2 | 22.263 | 6.5 | 1.58913 / 61.2 | element 2 |
| 3 | -86.385 | 0.15 | air |  |
| 4 | 19.537 | 2.5 | 1.60311 / 60.7 | element 3 |
| 5 | 34.061 | d5 | air |  |
| 6 | 34.061 | 0.7 | 1.7725 / 49.6 | element 4 |
| 7 | 7.704 | 2.81 | air |  |
| 8 | -9.296 | 0.7 | 1.7725 / 49.6 | element 5 |
| 9 | 8.159 | 2.5 | 1.84666 / 23.9 | element 6 |
| 10 | -202.944 | d10 | air |  |
| 11 | 20.149 | 2.8 | 1.51565 / 63.9 | element 7, asphere |
| 12 | -40.032 | d12 | air | asphere |
| 13 | -12.289 | 0.7 | 1.84666 / 23.9 | element 8 |
| 14 | -52.539 | 0.15 | air |  |
| 15 | 69.448 | 2.4 | 1.51565 / 63.9 | element 9, asphere |
| 16 | -15.345 | 0.15 | air | asphere |
| 17 | 72.398 | 4.4 | 1.51633 / 64.1 | element 10 |
| 18 | -11.254 | d18 | air |  |
| 19 | infinity | 20 | 1.58913 / 61.2 |  |
| 20 | infinity | 3.8 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 11 | -0.274177 | -1.31128E-06 | -7.58237E-07 | -8.43873E-09 | 3.01261E-10 | -1.17026E-13 | -1.30468E-13 |
| 12 | 17.8535 | 6.07434E-05 | -5.50251E-07 | 7.86301E-09 | -4.02727E-10 | 6.03112E-12 | -7.14396E-14 |
| 15 | 35.3841 | 5.16095E-05 | 1.40187E-06 | 1.61737E-09 | 1.78314E-10 | -1.98764E-11 | 1.07424E-13 |
| 16 | -3.74641 | 1.28704E-04 | 3.2444E-06 | 2.36725E-08 | -4.29119E-10 | 1.98064E-13 | -1.25096E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.161 | mm | 0.0246 | printed | lens table of Embodiment 2 (Table 6) in text.md |
| f_2 | focal length | position 2 | 31.693 | mm | 0.127 | printed | lens table of Embodiment 2 (Table 6) in text.md |
| f_3 | focal length | position 3 | 60.2 | mm | 0.241 | printed | lens table of Embodiment 2 (Table 6) in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces of Table 8 are for an object 2 m in front of surface 1. The calculated image then stays
  in one place within 0.002 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
