# Wide-angle lens, 20 elements, 11.1 mm, f/2

- lens: US8493663B2/example-1
- source: US8493663B2
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.1
- f_number: 2
- half_field_deg: 49.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
having the same". It has 20 elements and 3 aspheric surfaces. The focal length is 11.1 mm at f/2,
with a half field of 49.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1050 from surface 1.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.38 | 6 | 1.834 / 37.2 | element 1 |
| 2 | 89.84 | 10.23 | air |  |
| 3 | 164.87 | 9.95 | 1.497 / 70.2 | element 2 |
| 4 | 1248.23 | 0.1 | air |  |
| 5 | 75.23 | 3.5 | 1.806 / 40.9 | element 3, asphere |
| 6 | 38.6 | 10.11 | air |  |
| 7 | 82.42 | 3 | 1.773 / 49.6 | element 4 |
| 8 | 28.95 | 11.81 | air |  |
| 9 | infinity | 2.2 | 1.773 / 49.6 | element 5 |
| 10 | 39.76 | 9.07 | air |  |
| 11 | -166.87 | 8.14 | 1.648 / 33.8 | element 6 |
| 12 | -31.12 | 2.5 | 1.773 / 49.6 | element 7 |
| 13 | -221.76 | 13.68 | air |  |
| 14 | -76.28 | 2.7 | 1.808 / 22.8 | element 8 |
| 15 | 43.58 | 14.47 | 1.74 / 28.3 | element 9 |
| 16 | -90.1 | 0.1 | air |  |
| 17 | 88.22 | 11.15 | 1.654 / 39.7 | element 10 |
| 18 | -79.4 | 60.76 | air |  |
| 19 | 40.83 | 6.63 | 1.596 / 39.2 | element 11, stop |
| 20 | -31.64 | 3.19 | 1.757 / 47.8 | element 12 |
| 21 | 15.71 | 6.81 | 1.699 / 30.1 | element 13 |
| 22 | 67.33 | 11.79 | air |  |
| 23 | 43.69 | 5.74 | 1.487 / 70.2 | element 14 |
| 24 | -45.51 | 1.8 | 1.883 / 40.8 | element 15 |
| 25 | 36.68 | 10.55 | 1.497 / 81.6 | element 16 |
| 26 | -22.73 | 0.1 | air |  |
| 27 | -29.12 | 1.9 | 1.883 / 40.8 | element 17 |
| 28 | 38.72 | 7.63 | 1.729 / 54.7 | element 18 |
| 29 | -131.39 | 0.1 | air |  |
| 30 | 118.27 | 7.61 | 1.583 / 59.4 | element 19, asphere |
| 31 | -48.77 | 0.1 | air | asphere |
| 32 | 238.4 | 11.58 | 1.497 / 81.6 | element 20 |
| 33 | -37.31 | 2.5 | air |  |
| 34 | infinity | 43 | 1.517 / 64.2 |  |
| 35 | infinity | 5 | air |  |
| 36 | infinity | 23 | 1.805 / 25.4 |  |
| 37 | infinity | 6.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 2.027E-06 | -7.383E-10 | 4.952E-13 | -1.116E-16 |
| 30 | 0 | -3.296E-07 | 2.974E-10 | -7.255E-13 | -5.266E-16 |
| 31 | 0 | 4.741E-06 | 1.886E-09 | 1.23E-12 | -3.165E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.1 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
