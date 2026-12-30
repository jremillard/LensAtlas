# Camera lens, 4 elements, 4.44 mm, f/2

- lens: US8508862B2/example-7
- source: US8508862B2
- example: Example 7, in text.md
- type: camera lens
- elements: 4
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.44
- f_number: 2
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Image pickup lens and image pickup
apparatus". It has 4 elements and 8 aspheric surfaces. The focal length is 4.44 mm at f/2, with a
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
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -130.9654 | 0.9 | 1.53391 / 56 | element 1, asphere |
| 2 | 4.0913 | 5.754 | air | asphere |
| 3 | 6.371 | 2.998 | 1.69098 / 53 | element 2, asphere |
| 4 | -4.8659 | 0.3 | air | asphere |
| 5 | infinity | 1.146 | air | stop |
| 6 | -1.7536 | 0.701 | 1.614 / 25.5 | element 3, asphere |
| 7 | 10.0777 | 0.201 | air | asphere |
| 8 | 2.0947 | 2.003 | 1.53391 / 56 | element 4, asphere |
| 9 | -6.312 | 4.529 | air | asphere |
| 10 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 11.24949206 | 1.526265682E-03 | -5.762155848E-04 | -1.048103068E-04 | 6.733293619E-06 | -2.897881203E-06 | -6.916478223E-06 | 3.089912617E-06 |
| 2 | 0.173582692 | 8.544867933E-04 | 4.659104945E-04 | -1.073210421E-04 | -9.44947146E-05 | -4.620313625E-05 | -2.85647215E-06 | 1.567066824E-05 |
| 3 | 0.337688692 | 7.196676139E-04 | -1.361274811E-03 | 1.90609666E-03 | -2.48831457E-05 | -1.243661461E-03 | 8.312049474E-04 | -2.055739185E-04 |
| 4 | -10.193045329 | -1.952368044E-03 | 8.297910622E-04 | -9.117172982E-04 | -4.875147023E-04 | -9.765409396E-05 | 1.042960258E-03 | -7.046466571E-04 |
| 6 | -5.99072463 | 2.479755119E-03 | -1.77562425E-04 | -2.547610774E-03 | -3.595799712E-03 | 1.129350865E-03 | 9.279722127E-04 | -1.257936373E-03 |
| 7 | 3.856675263 | 2.972737887E-03 | -2.373308829E-03 | -3.327155786E-03 | -3.600846094E-04 | -4.086137953E-04 | -2.92067438E-04 | 4.361280167E-05 |
| 8 | -7.015090716 | -1.359796507E-03 | 2.153250397E-03 | 1.258453685E-03 | -1.579655091E-04 | -2.814442015E-04 | -1.963489928E-04 | 1.085288852E-04 |
| 9 | 4.598304644 | 1.464976416E-03 | 5.371762594E-03 | 9.222639365E-04 | 1.008149623E-03 | -3.544860943E-04 | 2.275811782E-04 | -1.322513352E-04 |

| surface | A10 |
|---|---|
| 1 | -4.554195101E-07 |
| 2 | -5.747018278E-06 |
| 3 | 1.260958786E-05 |
| 4 | 1.331407267E-04 |
| 6 | 3.593368878E-04 |
| 7 | 4.18836997E-05 |
| 8 | -3.544283044E-05 |
| 9 | 1.587394636E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.44 | mm | 0.0178 | printed | lens table of Example 7 in text.md |
| f_1 | focal length of element 1 |  | -7.41 | mm | 0.006 | printed | table 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Aperture: the patent says that each lens has an F-number of about 2.0; the table has none.
- Field: a total angle of about 60 degrees is told for all lenses together, not next to the table.
