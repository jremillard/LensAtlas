# Wide-angle lens, 15 elements, 7.14 mm, f/2.84

- lens: US9958656B2/example-8
- source: US9958656B2
- example: Example 8, TABLE-US-00008 in text.md
- type: wide-angle lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.14
- f_number: 2.84
- half_field_deg: 56.02
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using
the same". It has 15 elements and 7 aspheric surfaces. The focal length is 7.14 mm at f/2.84, with a
half field of 56.02 degrees.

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
- Half field: 56.015 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.75 | 2.7 | 1.72916 / 54.68 | element 1 |
| 2 | 20.15 | 4.1 | air |  |
| 3 | 17.017 | 3 | 1.8061 / 40.88 | element 2, asphere |
| 4 | 8.773 | 11.01 | air | asphere |
| 5 | -88.459 | 1.15 | 1.437 / 95.1 | element 3 |
| 6 | 17.864 | 3.68 | air |  |
| 7 | 25.15 | 2.5 | 1.90366 / 31.32 | element 4 |
| 8 | 44.634 | 16.46 | air |  |
| 9 | 33.761 | 3.79 | 1.59201 / 67.02 | element 5, asphere |
| 10 | -326.845 | 7.05 | air | asphere |
| 11 | infinity | 5.15 | air | stop |
| 12 | -35 | 0.7 | 2.00069 / 25.46 | element 6 |
| 13 | 963.652 | 0.65 | air |  |
| 14 | 65.292 | 2.46 | 1.84666 / 23.78 | element 7 |
| 15 | -25.858 | 0.5 | air |  |
| 16 | -34.852 | 0.7 | 1.91082 / 35.25 | element 8 |
| 17 | 765.081 | 7.84 | air |  |
| 18 | 15.416 | 3.35 | 1.497 / 81.61 | element 9, asphere |
| 19 | -769.308 | 0.15 | air | asphere |
| 20 | 23.354 | 1.83 | 1.804 / 46.58 | element 10 |
| 21 | 10.306 | 4.31 | 1.437 / 95.1 | element 11 |
| 22 | 39.932 | 0.53 | air |  |
| 23 | 16.986 | 6.1 | 1.437 / 95.1 | element 12 |
| 24 | -18.122 | 0.15 | air |  |
| 25 | -91.369 | 0.85 | 1.762 / 40.1 | element 13 |
| 26 | 22.184 | 3.97 | 1.437 / 95.1 | element 14 |
| 27 | -24.379 | 2.41 | 1.6935 / 53.18 | element 15 |
| 28 | -73.437 | 14.64 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.772 | -3.92747E-05 | 1.50395E-08 | 1.18115E-10 | -1.9618E-13 | -2.5965E-17 |
| 4 | -0.994 | -1.02952E-05 | -1.74449E-07 | 2.73995E-10 | 4.31904E-12 | -1.74697E-14 |
| 9 | 0 | 6.4642E-05 | 1.96489E-07 | 2.9923E-09 | 2.07686E-11 | 0 |
| 10 | 0 | 7.93076E-05 | 1.81734E-07 | 5.20927E-09 | 3.46579E-11 | 0 |
| 18 | 0 | -4.14573E-07 | 2.65414E-07 | -4.10155E-09 | 5.55192E-11 | 0 |
| 19 | 0 | 4.66839E-05 | 4.51038E-07 | -6.38088E-09 | 7.65812E-11 | 0 |
| 28 | 0 | 8.52243E-05 | 4.42744E-07 | -2.52365E-09 | 4.41834E-11 | -1.38054E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.14 | mm | 0.0286 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 56.015 deg | 9.7 | mm | 0.194 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
