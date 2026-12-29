# Zoom lens, 8 elements, 7.73 to 19.65 mm, f/2.59 to 2.58

- lens: US5315438A/example-9
- source: US5315438A
- example: Example 9, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.73 to 19.65
- f_number: 2.59 to 2.58
- half_field_deg: 22.2 to 8.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 7.73 to 19.65 mm at f/2.59 to 2.58, with a half field of 22.2
to 8.8 degrees. The table gives 3 positions.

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
| 1 | 7.73 | 2.59 | 22.2 | 0.763 | 0.8 | 8.88 | 1.160296 |
| 2 | 12.3 | 2.59 | 14.3 | 5.233 | 2.05 | 3.161 | 1.159988 |
| 3 | 19.65 | 2.58 | 8.8 | 8.74 | 0.804 | 0.9 | 1.159786 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.9248 | 0.8977 | 1.84666 / 23.78 | element 1 |
| 2 | 9.5685 | 0.17 | air |  |
| 3 | 9.8366 | 3.6 | 1.6968 / 56.49 | element 2 |
| 4 | 56.9294 | d4 | air |  |
| 5 | -99.7376 | 0.7 | 1.6968 / 56.49 | element 3 |
| 6 | 6.6025 | 1.0326 | air |  |
| 7 | 626.0198 | 0.8 | 1.617 / 62.79 | element 4 |
| 8 | 17.1099 | d8 | air |  |
| 9 | 9.3804 | 1.4983 | 1.84666 / 23.78 | element 5 |
| 10 | 13.3334 | d10 | air |  |
| 11 | infinity | 0.77 | air | stop |
| 12 | 4.1537 | 2.2702 | 1.72 / 50.25 | element 6, asphere |
| 13 | 113.1031 | 0.2724 | air |  |
| 14 | 5.4183 | 0.5719 | 1.80518 / 25.43 | element 7 |
| 15 | 2.521 | 0.4401 | air | asphere |
| 16 | 3.5815 | 1.4942 | 1.6935 / 53.23 | element 8 |
| 17 | 5.3748 | 2.0539 | air |  |
| 18 | infinity | 1.2 | 1.51633 / 64.15 |  |
| 19 | infinity | 3.3 | 1.54771 / 62.83 |  |
| 20 | infinity | 0.375 | air |  |
| 21 | infinity | 0.45 | 1.51633 / 64.15 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -7.8146E-04 | -4.2378E-05 | -6.8941E-06 |
| 15 | 0 | 2.1788E-04 | 2.1953E-04 | -1.5642E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.73 | mm | 0.0309 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 12.3 | mm | 0.051 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 19.65 | mm | 0.0786 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 12.4531). The
  printed focal length of the middle position is probably rounded or nominal.
