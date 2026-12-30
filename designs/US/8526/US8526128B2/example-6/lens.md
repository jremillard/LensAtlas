# Camera lens, 9 elements, 16.5 mm, f/2.64

- lens: US8526128B2/example-6
- source: US8526128B2
- example: Example 6, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.5
- f_number: 2.64
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Image-forming lens, and camera device and
portable information terminal device with the image-forming lens". It has 9 elements and 2 aspheric
surfaces. The focal length is 16.5 mm at f/2.64, with a half field of 41 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.37 | 0.9 | 1.4875 / 70.2 | element 1 |
| 2 | 7.38 | 6.19 | air | asphere |
| 3 | -17.41 | 1.09 | 1.72 / 43.7 | element 2 |
| 4 | -71.59 | 0.1 | air |  |
| 5 | 27.5 | 2.82 | 1.883 / 40.8 | element 3 |
| 6 | -18.41 | 0.16 | air |  |
| 7 | -16.65 | 0.8 | 1.8467 / 23.8 | element 4 |
| 8 | -30.89 | 2.15 | air |  |
| 9 | infinity | 4.99 | air | stop |
| 10 | 19.96 | 3.54 | 1.883 / 40.8 | element 5 |
| 11 | -22.52 | 0.1 | air |  |
| 12 | -36.72 | 0.8 | 1.5927 / 35.3 | element 6 |
| 13 | 25.84 | 2.88 | air |  |
| 14 | -13.25 | 0.8 | 1.8467 / 23.8 | element 7 |
| 15 | 33.34 | 3.3 | 1.883 / 40.8 | element 8 |
| 16 | -28.69 | 0.1 | air |  |
| 17 | -856.38 | 2.32 | 1.864 / 40.6 | element 9 |
| 18 | -25.13 | 13.3 | air | asphere |
| 19 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.470617 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.562 | 9.683E-05 | 1.527E-06 | 9.114E-09 | 2.182E-11 | 4.684E-12 | 0 | 0 |
| 18 | 1.983 | 1.14E-04 | -2.788E-07 | 1.672E-08 | -2.084E-10 | 9.983E-13 | 4.464E-15 | -6.342E-17 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 18 | 1.7E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.5 | mm | 0.066 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
- The spaces after surface 9, 18 of the patent change with the object distance. For an object at 200
  mm the patent prints 4.64 and 14.4. These do not fit that distance: they bring an object at 245 mm
  to a focus, which is about 300 mm from the image plane. So the lens is given at infinity only.
- The half field is the one the text names for this example.
