# Zoom lens, 16 elements, 9.3 to 29.1 mm, f/1.8 to 2.9

- lens: US10409043B2/example-1
- source: US10409043B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.3 to 29.1
- f_number: 1.8 to 2.9
- half_field_deg: 42.55 to 14.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus and method for manufacturing variable magnification optical system". It has 16 elements
and 7 aspheric surfaces. The focal length is 9.3 to 29.1 mm at f/1.8 to 2.9, with a half field of
42.55 to 14.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d12 | d25 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 9.3 | 1.8 | 42.55 | 1.2 | 21.4 | 5.2 | 9.8 |
| 2 | 19.1 | 2.5 | 22.35 | 13.4 | 5.4 | 8.94 | 15 |
| 3 | 29.1 | 2.9 | 14.9 | 23.6 | 1.5 | 16.23 | 14.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.52 | 1.6 | 1.94595 / 17.98 | element 1 |
| 2 | 38.097 | 6.31 | 1.804 / 46.6 | element 2 |
| 3 | 299.948 | d3 | air |  |
| 4 | 4632.762 | 0.2 | 1.56093 / 36.64 | element 3, asphere |
| 5 | 105.387 | 1.51 | 1.883 / 40.66 | element 4 |
| 6 | 11.7 | 6.42 | air |  |
| 7 | -78.778 | 4.04 | 1.72916 / 54.61 | element 5 |
| 8 | 44.775 | 3.44 | 1.84666 / 23.78 | element 6 |
| 9 | -31.132 | 1.04 | air |  |
| 10 | -18.713 | 2.38 | 1.69895 / 30.13 | element 7 |
| 11 | -13.113 | 0.9 | 1.85135 / 40.1 | element 8 |
| 12 | -35.882 | d12 | air | asphere |
| 13 | infinity | 0.8 | air | stop |
| 14 | 21.574 | 3.26 | 1.55332 / 71.67 | element 9, asphere |
| 15 | -59.84 | 0.3 | air | asphere |
| 16 | 35.781 | 4.78 | 1.84666 / 23.78 | element 10 |
| 17 | -14.139 | 0.8 | 1.72825 / 28.38 | element 11 |
| 18 | 24.505 | 2.16 | air |  |
| 19 | -28.756 | 1.5 | 1.80809 / 22.74 | element 12 |
| 20 | 24.289 | 4.3 | 1.49782 / 82.57 | element 13 |
| 21 | -14.921 | 0.5 | air |  |
| 22 | 24.289 | 2.68 | 1.4971 / 81.49 | element 14, asphere |
| 23 | -70 | 1.5 | air | asphere |
| 24 | 34.328 | 0.8 | 1.49782 / 82.57 | element 15 |
| 25 | 16.185 | d25 | air |  |
| 26 | 28.15 | 2.21 | 1.4971 / 81.49 | element 16, asphere |
| 27 | 254.991 | d27 | air |  |
| 28 | infinity | 0.5 | 1.5168 / 63.88 |  |
| 29 | infinity | 1.11 | air |  |
| 30 | infinity | 1.59 | 1.5168 / 63.88 |  |
| 31 | infinity | 0.3 | air |  |
| 32 | infinity | 0.7 | 1.5168 / 63.88 |  |
| 33 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 4.41073E-05 | -1.57931E-07 | 4.69697E-10 | -7.44801E-13 |
| 12 | 0 | -1.2035E-05 | -8.15569E-08 | 3.91594E-10 | -3.58987E-12 |
| 14 | 0 | -3.13883E-06 | -1.57686E-08 | -1.08799E-09 | 0 |
| 15 | 0 | 5.6346E-05 | 4.7052E-09 | 0 | 0 |
| 22 | 0 | -1.4139E-05 | -4.37524E-07 | 0 | 0 |
| 23 | 0 | -5.50201E-07 | -4.06545E-07 | -1.23018E-09 | 1.33941E-11 |
| 26 | 0 | 4.04787E-06 | -4.49391E-08 | 2.9765E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.3 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 42.55 deg, position 1 | 8 | mm | 0.16 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 19.1 | mm | 0.0764 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
