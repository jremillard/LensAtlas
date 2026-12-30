# Zoom lens, 7 elements, 5.04 to 18.3 mm, f/2.83 to 5.88

- lens: US7940474B2/embodiment-3
- source: US7940474B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.04 to 18.3
- f_number: 2.83 to 5.88
- half_field_deg: 37.95 to 12.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Compact zoom lens". It has 7 elements
and 3 aspheric surfaces. The focal length is 5.04 to 18.3 mm at f/2.83 to 5.88, with a half field of
37.95 to 12.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.04 | 2.83 | 37.95 | 13.2 | 4.62 | 2.32 | 0.414676 |
| 2 | 9.58 | 3.81 | 22.3 | 4.91 | 8.52 | 3.15 | 0.399774 |
| 3 | 18.3 | 5.88 | 12.1 | 1 | 18.2 | 2.8 | 0.344667 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.4172 | 1.1 | 1.858 / 40.1 | element 1, asphere |
| 2 | 4.14907 | 2.02568 | air | asphere |
| 3 | 8.20443 | 1.64259 | 1.92286 / 20.9 | element 2 |
| 4 | 15.99 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 5.2306 | 1.53654 | 1.766 / 46.8 | element 3, asphere |
| 7 | -163.89 | 0.25622 | air |  |
| 8 | 7.16589 | 1.19205 | 1.51742 / 52.2 | element 4 |
| 9 | 220.228 | 0.45 | 1.92286 / 20.9 | element 5 |
| 10 | 3.8578 | 0.56808 | air |  |
| 11 | 18.4079 | 0.9971 | 1.92286 / 20.9 | element 6 |
| 12 | -35.873 | d12 | air |  |
| 13 | 16.2882 | 1.62219 | 1.48745 / 70.4 | element 7 |
| 14 | -40.957 | d14 | air |  |
| 15 | infinity | 0.3 | 1.51678 / 64.2 |  |
| 16 | infinity | 0.3 | air |  |
| 17 | infinity | 0.5 | 1.51678 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -4.6668E-04 | 1.41568E-05 | -2.15957E-07 | 1.34781E-09 |
| 2 | -0.462184 | -7.88756E-04 | -1.55754E-05 | 1.12464E-06 | -4.19529E-08 |
| 6 | -1 | 3.0449E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.04 | mm | 0.0202 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 9.58 | mm | 0.0383 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 18.3 | mm | 0.0732 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
