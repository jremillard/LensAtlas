# Zoom lens, 6 elements, 39.32 to 125.595 mm, f/4.86 to 12.78

- lens: US6480342B1/embodiment-10
- source: US6480342B1
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.32 to 125.595
- f_number: 4.86 to 12.78
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 2
aspheric surfaces. The focal length is 39.32 to 125.595 mm at f/4.86 to 12.78. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 |
|---|---|---|---|---|---|
| 1 | 39.32 | 4.86 | not given | 14.17 | 9.85 |
| 2 | 69.855 | 7.86 | not given | 6.34 | 37.79 |
| 3 | 125.595 | 12.78 | not given | 1.86 | 88.8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 689.141 | 1.5 | 1.8061 / 40.73 | element 1 |
| 2 | 57.969 | 5.71 | air | asphere |
| 3 | 81.167 | 1.59 | 1.6727 / 32.1 | element 2 |
| 4 | 25.787 | 4.74 | 1.56384 / 60.7 | element 3 |
| 5 | -13.975 | 1 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -84.149 | 2 | 1.52542 / 55.78 | element 4, asphere |
| 8 | -236.129 | 0.39 | air |  |
| 9 | -1331.61 | 3.25 | 1.58144 / 40.75 | element 5 |
| 10 | -41.906 | 4.04 | air |  |
| 11 | -11.038 | 1.55 | 1.72916 / 54.68 | element 6 |
| 12 | -47.95 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 72.859 | 3.22274E-05 | 4.62585E-07 | -4.86977E-08 | 1.82364E-09 | -3.17805E-11 |
| 7 | -83.787 | 4.51047E-05 | 1.68665E-07 | 8.48532E-09 | -9.3458E-11 | 3.41451E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.32 | mm | 0.157 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 69.855 | mm | 0.279 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 125.595 | mm | 0.502 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
