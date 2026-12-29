# Zoom lens, 8 elements, 7.73 to 19.65 mm, f/2.7

- lens: US5315438A/example-12
- source: US5315438A
- example: Example 12, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.73 to 19.65
- f_number: 2.7
- half_field_deg: 22.2 to 8.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 7.73 to 19.65 mm at f/2.7, with a half field of 22.2 to 8.8
degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 7.73 | 2.7 | 22.2 | 0.763 | 0.8 | 7.981 | 1.160391 |
| 2 | 12.3 | 2.7 | 14.3 | 4.869 | 1.75 | 2.925 | 1.160486 |
| 3 | 19.65 | 2.7 | 8.8 | 7.994 | 0.8 | 0.75 | 1.160604 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.9767 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 9.7971 | 0.2 | air |  |
| 3 | 10.0438 | 4.1835 | 1.6968 / 56.49 | element 2 |
| 4 | 227.2647 | d4 | air |  |
| 5 | 209.6798 | 0.7 | 1.6968 / 56.49 | element 3 |
| 6 | 8.7851 | 1.206 | air |  |
| 7 | -13.6756 | 0.7 | 1.617 / 62.79 | element 4 |
| 8 | 12.3656 | d8 | air |  |
| 9 | 201.0213 | 1.4 | 1.84666 / 23.78 | element 5 |
| 10 | -28.0333 | d10 | air |  |
| 11 | infinity | 0.9 | air | stop |
| 12 | 4.7487 | 2.4714 | 1.72 / 50.25 | element 6, asphere |
| 13 | -49.1209 | 0.9307 | air |  |
| 14 | 13.8198 | 0.8 | 1.80518 / 25.43 | element 7 |
| 15 | 3.0082 | 0.4048 | air |  |
| 16 | 4.1855 | 2.7 | 1.6935 / 53.23 | element 8, asphere |
| 17 | 18.5593 | 1.4745 | air |  |
| 18 | infinity | 1.2 | 1.51633 / 64.15 |  |
| 19 | infinity | 3.3 | 1.54771 / 62.83 |  |
| 20 | infinity | 0.375 | air |  |
| 21 | infinity | 0.45 | 1.51633 / 64.15 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -6.915E-04 | -3.6397E-05 | -7.0931E-07 |
| 16 | 0 | -3.4372E-04 | 5.6876E-06 | 1.8989E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.73 | mm | 0.0309 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 12.3 | mm | 0.051 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 19.65 | mm | 0.0786 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 12.446). The
  printed focal length of the middle position is probably rounded or nominal.
