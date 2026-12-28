# Wide-angle lens, 18 elements, 7.14 mm, f/2.88

- lens: US9958656B2/example-4
- source: US9958656B2
- example: Example 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.14
- f_number: 2.88
- half_field_deg: 57.34
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using
the same". It has 18 elements and 5 aspheric surfaces. The focal length is 7.14 mm at f/2.88, with a
half field of 57.34 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.345 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37 | 2.7 | 1.72916 / 54.68 | element 1 |
| 2 | 23.294 | 4.61 | air |  |
| 3 | 15.303 | 3 | 1.497 / 81.61 | element 2, asphere |
| 4 | 7.04 | 7.74 | air | asphere |
| 5 | 29.056 | 1.5 | 1.7725 / 49.6 | element 3 |
| 6 | 13.182 | 6.86 | air |  |
| 7 | -80.091 | 1.15 | 1.497 / 81.61 | element 4 |
| 8 | 43.856 | 0.15 | air |  |
| 9 | 23.035 | 2.69 | 1.90366 / 31.32 | element 5 |
| 10 | 51.336 | 11.72 | air |  |
| 11 | 48.901 | 0.7 | 1.91082 / 35.25 | element 6 |
| 12 | 18.59 | 3.75 | 1.59551 / 39.24 | element 7 |
| 13 | -39.293 | 9.7 | air |  |
| 14 | infinity | 1.1 | air | stop |
| 15 | -130.484 | 1.97 | 1.497 / 81.61 | element 8 |
| 16 | -19.063 | 0.15 | air |  |
| 17 | -50.921 | 0.7 | 1.90366 / 31.32 | element 9 |
| 18 | 56.454 | 0.1 | air |  |
| 19 | 30.992 | 2 | 1.8081 / 22.76 | element 10 |
| 20 | -250.664 | 1.04 | air |  |
| 21 | -24.263 | 0.95 | 1.883 / 40.76 | element 11 |
| 22 | -143.209 | 6.3 | air |  |
| 23 | 17.086 | 2.28 | 1.497 / 81.61 | element 12, asphere |
| 24 | 40.405 | 0.15 | air | asphere |
| 25 | 17.368 | 0.7 | 1.7859 / 44.2 | element 13 |
| 26 | 10.435 | 5.51 | 1.497 / 81.54 | element 14 |
| 27 | -312.041 | 0.58 | air |  |
| 28 | 22.554 | 5.3 | 1.497 / 81.54 | element 15 |
| 29 | -18.597 | 0.15 | air |  |
| 30 | -50.357 | 0.7 | 1.6968 / 55.53 | element 16 |
| 31 | 10.5 | 7.3 | 1.497 / 81.61 | element 17 |
| 32 | -17.212 | 0 | air |  |
| 33 | -17.212 | 1 | 1.58913 / 61.15 | element 18 |
| 34 | -97.678 | 15.35 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -5.713 | -1.53844E-05 | 1.54E-07 | -5.67341E-10 | 1.06505E-12 | -8.3117E-16 |
| 4 | -1.609 | 4.52714E-05 | 4.84524E-07 | -4.37664E-09 | 1.81465E-11 | -4.19363E-14 |
| 23 | 0 | 8.1754E-05 | 6.49637E-07 | 7.35251E-10 | 1.30349E-11 | 0 |
| 24 | 0 | 1.47109E-04 | 7.88511E-07 | 5.6594E-09 | -1.38973E-11 | 0 |
| 34 | 0 | 9.13377E-05 | 6.1052E-07 | -9.20991E-09 | 1.55621E-10 | -8.73252E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.14 | mm | 0.0286 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 57.345 deg | 10.21 | mm | 0.204 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
