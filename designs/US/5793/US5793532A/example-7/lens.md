# Zoom lens, 6 elements, 25 to 60 mm, f/4.65 to 8.07

- lens: US5793532A/example-7
- source: US5793532A
- example: Example 7, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25 to 60
- f_number: 4.65 to 8.07
- half_field_deg: 33.9 to 15.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 6 elements and 3
aspheric surfaces. The focal length is 25 to 60 mm at f/4.65 to 8.07, with a half field of 33.9 to
15.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d10 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 25 | 4.65 | 33.9 | 10.8056 | 0.6 | 14.9198 | 6.493867 |
| 2 | 38.8 | 6 | 24.3 | 9.1777 | 1.8568 | 9.954 | 21.798917 |
| 3 | 60 | 8.07 | 15.9 | 2.9757 | 2.6053 | 9.0618 | 35.80363 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -61.6724 | 1.32 | 1.72916 / 54.68 | element 1 |
| 2 | 48.3801 | d2 | air | asphere |
| 3 | 17.5798 | 2.013 | 1.60342 / 38.01 | element 2 |
| 4 | -234.3015 | 1.053 | air |  |
| 5 | -151.0186 | 1.25 | 1.76182 / 26.52 | element 3, asphere |
| 6 | 17.6159 | d6 | air |  |
| 7 | 10.0707 | 1.2 | 1.72342 / 37.95 | element 4 |
| 8 | 6.4989 | 4 | 1.53172 / 48.91 | element 5 |
| 9 | -15.2278 | 0.8 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -9.1574 | 1.8 | 1.72916 / 54.68 | element 6, asphere |
| 12 | -30.4726 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.6801E-05 | -6.5833E-09 | 1.3631E-09 | -7.5952E-12 |
| 5 | 0 | -9.7765E-05 | -1.4091E-07 | -1.8522E-08 | 3.1154E-10 |
| 11 | 0 | -4.395E-05 | -2.5247E-06 | 6.9385E-08 | -7.4871E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25 | mm | 0.1 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 38.8 | mm | 0.155 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
