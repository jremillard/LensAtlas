# Camera lens, 4 elements, 4.45 mm, f/2

- lens: US8508862B2/example-5
- source: US8508862B2
- example: Example 5, in text.md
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
apparatus". It has 4 elements and 2 aspheric surfaces. The focal length is 4.45 mm at f/2, with a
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
| 1 | -19.8809 | 0.9 | 1.48749 / 70.2 | element 1 |
| 2 | 4.0158 | 4.939 | air |  |
| 3 | infinity | 0.202 | air | stop |
| 4 | 4.5092 | 2.914 | 1.883 / 40.8 | element 2 |
| 5 | -26.1775 | 0.567 | air |  |
| 6 | -8.7832 | 0.7 | 1.92286 / 18.9 | element 3 |
| 7 | 5.9625 | 0.204 | air |  |
| 8 | 4.0404 | 2 | 1.80348 / 40.4 | element 4, asphere |
| 9 | -16.464 | 4.193 | air | asphere |
| 10 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 8 | 1.649144471 | -4.652144836E-03 | 9.895083359E-03 | -2.276779822E-02 | 9.953513298E-03 | 8.074522583E-03 | -1.171582453E-02 | 5.106903139E-03 |
| 9 | 18.83468751 | -1.919688115E-03 | 3.321459082E-03 | 1.305029618E-02 | -1.68946153E-02 | 8.162432445E-03 | -1.049080871E-04 | -1.050520151E-03 |

| surface | A10 |
|---|---|
| 8 | -8.141031646E-04 |
| 9 | 2.18955607E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.45 | mm | 0.0178 | printed | lens table of Example 5 in text.md |
| f_1 | focal length of element 1 |  | -6.77 | mm | 0.006 | printed | table 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Aperture: the patent says that each lens has an F-number of about 2.0; the table has none.
- Field: a total angle of about 60 degrees is told for all lenses together, not next to the table.
