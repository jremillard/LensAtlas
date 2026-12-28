# Wide-angle lens, 14 elements, 6.95 mm, f/2.88

- lens: US9958656B2/example-13
- source: US9958656B2
- example: Example 13, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.95
- f_number: 2.88
- half_field_deg: 58.07
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using
the same". It has 14 elements and 8 aspheric surfaces. The focal length is 6.95 mm at f/2.88, with a
half field of 58.07 degrees.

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
- Half field: 58.07 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40 | 2.5 | 1.883 / 40.8 | element 1 |
| 2 | 22.53 | 4.89 | air |  |
| 3 | 27.243 | 2.5 | 1.883 / 40.8 | element 2 |
| 4 | 18.157 | 2.79 | air |  |
| 5 | 20.564 | 2.5 | 1.8061 / 40.88 | element 3, asphere |
| 6 | 11.636 | 11.44 | air | asphere |
| 7 | -73.513 | 1.75 | 1.497 / 81.54 | element 4 |
| 8 | 24.987 | 4.2 | 1.90366 / 31.32 | element 5 |
| 9 | 98.362 | 29 | air |  |
| 10 | 16.348 | 3.72 | 1.8061 / 40.88 | element 6, asphere |
| 11 | 21.877 | 6.8 | air | asphere |
| 12 | infinity | 1.25 | air | stop |
| 13 | 37.981 | 0.95 | 1.72 / 46.02 | element 7 |
| 14 | 26.359 | 3.22 | 1.497 / 81.54 | element 8 |
| 15 | -15.49 | 1.44 | air |  |
| 16 | -10.95 | 0.8 | 1.51633 / 64.14 | element 9 |
| 17 | 12.238 | 2.98 | 1.497 / 81.54 | element 10 |
| 18 | 170.879 | 0.15 | air |  |
| 19 | 20.681 | 4.25 | 1.437 / 95.1 | element 11 |
| 20 | -17.74 | 0.15 | air |  |
| 21 | 112.166 | 2.85 | 1.497 / 81.61 | element 12, asphere |
| 22 | -18.752 | 1 | air | asphere |
| 23 | -137.026 | 0.8 | 1.90366 / 31.32 | element 13 |
| 24 | 19.525 | 1.64 | air |  |
| 25 | 39.261 | 4.13 | 1.51633 / 64.06 | element 14, asphere |
| 26 | -34.524 | 15.52 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | 6.57195E-05 | -5.09445E-07 | 1.47888E-09 | -1.69855E-12 | 0 |
| 6 | -0.5 | 7.32025E-05 | -7.37876E-07 | -3.81674E-10 | 1.47076E-11 | -4.50516E-14 |
| 10 | 0 | 4.79125E-05 | 4.73335E-08 | 7.67036E-09 | -5.60898E-11 | 0 |
| 11 | 5.585 | 2.36048E-05 | -3.8429E-07 | 1.77462E-08 | -3.54139E-10 | 0 |
| 21 | 0 | -8.24382E-05 | -6.06057E-07 | 4.46043E-09 | 3.33433E-11 | 0 |
| 22 | 0 | 1.56244E-05 | -5.11423E-07 | 7.02354E-09 | 2.24911E-11 | 0 |
| 25 | 0 | 4.75833E-06 | -2.33909E-07 | 8.62893E-10 | 0 | 0 |
| 26 | 0 | 2.88478E-05 | -2.44406E-07 | 7.6429E-10 | -5.65104E-12 | 3.44034E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.95 | mm | 0.0278 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 58.07 deg | 10.12 | mm | 0.202 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
