# Camera lens, 4 elements, 4.45 mm, f/2

- lens: US8508862B2/example-2
- source: US8508862B2
- example: Example 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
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
apparatus". It has 4 elements and 6 aspheric surfaces. The focal length is 4.45 mm at f/2, with a
half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.1912 | 0.9 | 1.58913 / 61.2 | element 1 |
| 2 | 6.6386 | 6.078 | air |  |
| 3 | 6.5919 | 2.998 | 1.69098 / 53 | element 2, asphere |
| 4 | -4.7202 | 0.331 | air | asphere |
| 5 | infinity | 1.074 | air | stop |
| 6 | -1.9901 | 0.701 | 1.614 / 25.5 | element 3, asphere |
| 7 | 10.5287 | 0.203 | air | asphere |
| 8 | 2.2688 | 2 | 1.53391 / 56 | element 4, asphere |
| 9 | -8.8239 | 4.201 | air | asphere |
| 10 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 3 | -1.3164242 | -4.679225E-04 | -1.280599E-03 | 1.990055E-03 | -5.223815E-05 | -1.27112E-03 | 8.592271E-04 | -2.319489E-04 | 2.288504E-05 |
| 4 | -8.466791 | -1.828666E-03 | 1.62862E-03 | -3.032541E-04 | -3.955487E-04 | -4.199751E-04 | 6.414328E-04 | -2.629731E-04 | 3.584034E-05 |
| 6 | -7.7816612 | 7.139665E-03 | 5.135507E-03 | -2.692152E-03 | -4.433301E-03 | 1.067722E-03 | 1.433973E-03 | -7.827731E-04 | 1.186066E-04 |
| 7 | -20.26323 | 1.545839E-02 | 2.526383E-03 | -1.210204E-02 | -2.538679E-03 | 2.891343E-03 | -1.898149E-04 | 1.957206E-05 | -4.410515E-05 |
| 8 | -7.8454445 | 1.247167E-02 | -7.594276E-03 | 1.04683E-04 | 2.088273E-04 | -4.077777E-04 | -2.372916E-04 | 3.917818E-04 | -9.503213E-05 |
| 9 | 11.141941 | 1.89856E-03 | 5.960888E-03 | 1.496557E-03 | 7.986443E-04 | -7.652755E-04 | 5.512776E-05 | 1.200995E-04 | -1.834529E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.45 | mm | 0.0178 | printed | lens table of Example 2 in text.md |
| f_1 | focal length of element 1 |  | -7.72 | mm | 0.006 | printed | table 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Aperture: the patent says that each lens has an F-number of about 2.0; the table has none.
- Field: a total angle of about 60 degrees is told for all lenses together, not next to the table.
