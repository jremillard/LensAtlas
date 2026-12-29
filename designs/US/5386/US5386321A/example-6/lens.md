# Zoom lens, 5 elements, 39.2 to 78 mm, f/4 to 8

- lens: US5386321A/example-6
- source: US5386321A
- example: Example 6, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.2 to 78
- f_number: 4 to 8
- half_field_deg: 28.85 to 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 5 elements and 2
aspheric surfaces. The focal length is 39.2 to 78 mm at f/4 to 8, with a half field of 28.85 to 15.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 39.2 | 4 | 28.85 | 16.9499 | 6.593823 |
| 2 | 55.3 | 5.7 | 21.35 | 8.7882 | 23.286084 |
| 3 | 78 | 8 | 15.5 | 3.0002 | 46.847163 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.482 | 2 | 1.49216 / 57.5 | element 1 |
| 2 | 27.315 | 6.053 | air | asphere |
| 3 | 77.1868 | 1.6 | 1.64769 / 33.8 | element 2 |
| 4 | 21.366 | 7.01 | 1.47069 / 67.39 | element 3 |
| 5 | -14.2345 | 1 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -43.1827 | 3.5 | 1.49216 / 57.5 | element 4 |
| 8 | -23.4296 | 5.561 | air | asphere |
| 9 | -11.7187 | 1.9 | 1.48749 / 70.2 | element 5 |
| 10 | -871.4262 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 6.3085 | 4.0364E-05 | -7.3843E-08 | 1.2057E-08 | -7.8879E-11 |
| 8 | -0.0032 | -3.327E-05 | -9.9132E-08 | -2.4353E-09 | 7.7832E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.2 | mm | 0.157 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 55.3 | mm | 0.221 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
