# Wide-angle lens, 8 elements, 1.574 mm, f/4

- lens: US11231561B2/table-1
- source: US11231561B2
- example: Table 1, in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.574
- f_number: 4
- half_field_deg: 99
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by MAXELL, LTD. from the patent "Imaging lens system and imaging device comprising
seven lenses of −−++−+− refractive powers". It has 8 elements and 12 aspheric surfaces. The focal
length is 1.574 mm at f/4, with a half field of 99 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2725 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 99.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.991 | 1 | 1.804 / 46.5 | element 1 |
| 2 | 4.378 | 2.564 | air |  |
| 3 | 15.662 | 1.281 | 1.545 / 56.2 | element 2, asphere |
| 4 | 1.861 | 1.717 | air | asphere |
| 5 | 42.187 | 2.565 | 1.661 / 20.4 | element 3, asphere |
| 6 | -5.885 | 0.545 | air | , asphere |
| 7 | infinity | 0.03 | air |  |
| 8 | infinity | 0.497 | air |  |
| 9 | -23.411 | 1.919 | 1.553 / 71.7 | element 4, asphere |
| 10 | -2.531 | 0.172 | air | asphere |
| 11 | 26.652 | 1.594 | 1.661 / 20.4 | element 5, asphere |
| 12 | 2.44 | 0.02 | 1.502 / 51 | element 6, asphere |
| 13 | 2.44 | 2.977 | 1.545 / 56.2 | element 7, asphere |
| 14 | -3.973 | 0.1 | air | asphere |
| 15 | -11.079 | 0.63 | 1.545 / 56.2 | element 8, asphere |
| 16 | -81.773 | 0.1 | air | asphere |
| 17 | infinity | 0.7 | 1.517 / 64.2 |  |
| 18 | infinity | 1.588 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -3.212063E-03 | 9.51408E-05 | -1.138907E-06 | -1.86512E-08 | 0 | 0 |
| 4 | -0.584698029 | 1.537786E-03 | -1.067514E-03 | 3.593001E-06 | 0 | 0 | 0 |
| 5 | 0 | 5.00712E-03 | -2.332544E-04 | 1.323046E-04 | 0 | 0 | 0 |
| 6 | 0 | 8.551587E-03 | -2.371804E-03 | 1.184827E-03 | -1.454256E-04 | 0 | 0 |
| 9 | 0 | -8.17323E-03 | -1.237787E-03 | -1.891273E-04 | 0 | 0 | 0 |
| 10 | -0.014941829 | 5.043637E-03 | -3.462408E-04 | 5.52684E-05 | 0 | 0 | 0 |
| 11 | 0 | 2.779169E-03 | 1.548943E-04 | 0 | 0 | 0 | 0 |
| 12 | -0.2095437 | 6.975202E-03 | 1.125342E-04 | -1.626998E-04 | 0 | 0 | 0 |
| 13 | -0.2095437 | 9.975202E-03 | 1.125342E-04 | -1.626998E-04 | 0 | 0 | 0 |
| 14 | 0 | 2.363654E-02 | -4.434208E-03 | 6.40475E-04 | -2.956144E-05 | 0 | 0 |
| 15 | 0 | 1.150292E-02 | -2.329412E-03 | 5.690953E-05 | 0 | 0 | 0 |
| 16 | 0 | -1.331737E-02 | 3.993663E-03 | -9.674284E-04 | 9.632779E-05 | -3.320306E-06 | 6.930747E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.574 | mm | 0.0063 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
