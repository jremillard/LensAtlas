# Camera lens, 4 elements, 4.45 mm, f/2

- lens: US8508862B2/example-3
- source: US8508862B2
- example: Example 3, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.45
- f_number: 2
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Image pickup lens and image pickup
apparatus". It has 4 elements and 3 aspheric surfaces. The focal length is 4.45 mm at f/2, with a
half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.7687 | 0.9 | 1.69098 / 53 | element 1, asphere |
| 2 | 3.7445 | 2.974 | air |  |
| 3 | infinity | 0.201 | air | stop |
| 4 | 4.9436 | 2.998 | 1.883 / 40.8 | element 2 |
| 5 | -11.5885 | 1.098 | air |  |
| 6 | -4.1105 | 0.701 | 1.92286 / 18.9 | element 3 |
| 7 | 198.2276 | 0.2 | air |  |
| 8 | 5.5822 | 2 | 1.69098 / 53 | element 4, asphere |
| 9 | -6.1015 | 5.688 | air | asphere |
| 10 | infinity | 0.25 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.497 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 19 | -2.233114714E-04 | 2.639754213E-03 | -1.153737732E-03 | 3.511654658E-04 | 0 | 0 | 0 |
| 8 | 2.627027355 | -3.589776921E-03 | 6.084069408E-03 | -8.672323595E-03 | -4.158164469E-04 | 7.032788895E-03 | -5.350731115E-03 | 1.688506094E-03 |
| 9 | 4.018784265 | 9.896544867E-04 | 2.898307826E-04 | 9.75810419E-03 | -4.44980697E-03 | -1.73472051E-03 | 3.071945302E-03 | -1.282136406E-03 |

| surface | A10 |
|---|---|
| 1 | 0 |
| 8 | -2.029192614E-04 |
| 9 | 1.91829344E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.45 | mm | 0.0178 | printed | lens table of Example 3 in text.md |
| f_1 | focal length of element 1 |  | -4.17 | mm | 0.006 | printed | table 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Aperture: the patent says that each lens has an F-number of about 2.0; the table has none.
- Field: a total angle of about 60 degrees is told for all lenses together, not next to the table.
