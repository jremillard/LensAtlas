# Camera lens, 7 elements, 16.978 mm, f/2.87

- lens: US10101565B2/example-4
- source: US10101565B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.978
- f_number: 2.87
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 4 aspheric surfaces. The focal length is 16.978 mm at f/2.87, with a half field of 38.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.667 | 0.5 | 1.5927 / 35.31 | element 1 |
| 2 | 6.365 | 2.28 | 1.883 / 40.76 | element 2 |
| 3 | 51.962 | 1.14 | air |  |
| 4 | infinity | 1.4 | air | stop |
| 5 | -10.752 | 0.5 | 1.69895 / 30.13 | element 3 |
| 6 | 8.04 | 3.11 | 1.883 / 40.76 | element 4 |
| 7 | -10.931 | 1.17 | air |  |
| 8 | -5.94573 | 1.55 | 1.56867 / 58.5 | element 5, asphere |
| 9 | -8.24153 | 4.493 | air | asphere |
| 10 | 258.28672 | 1.201 | 1.68201 / 31.43 | element 6, asphere |
| 11 | 49.52891 | 0.249 | air | asphere |
| 12 | 120.6635 | 1.35 | 1.883 / 40.76 | element 7 |
| 13 | -100 | 2 | air |  |
| 14 | infinity | 1.3 | 1.49784 / 54.98 |  |
| 15 | infinity | 2.613 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 8 | -1 | 2.2861522E-03 | -4.9949435E-03 | 3.3483386E-03 | -7.5015518E-04 | -5.1750522E-04 | 4.298391E-04 | -1.0672695E-04 |
| 9 | -1 | 2.0691587E-03 | -3.000813E-03 | 1.3122157E-03 | -6.5288011E-06 | -1.8624413E-04 | 5.1647792E-05 | 7.2025229E-06 |
| 10 | -1 | 4.8771996E-03 | -5.4214725E-03 | 7.629411E-04 | 1.8556499E-04 | -6.9206783E-05 | 6.8919389E-07 | 2.4062138E-06 |
| 11 | -1 | 3.8734129E-03 | -3.3186465E-03 | 1.5175402E-04 | 1.4610124E-04 | -2.6560802E-05 | -1.4902317E-06 | 8.3140486E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 8 | -2.6097596E-05 | 3.1013165E-05 | -7.7837347E-06 | -1.7599849E-06 | 1.2281672E-06 | -9.1395399E-08 | -6.0784881E-08 |
| 9 | -5.7239776E-06 | 6.1758754E-07 | 2.439896E-07 | -7.3886864E-08 | -1.4360895E-09 | 2.9375274E-09 | -1.9017547E-10 |
| 10 | -1.9065419E-07 | -4.5583276E-08 | 5.3485862E-09 | 5.5459375E-10 | -8.1148605E-11 | -4.5531991E-12 | 7.677907E-13 |
| 11 | -2.8759497E-08 | -1.2225967E-08 | 9.446107E-10 | 8.3855914E-11 | -9.9278279E-12 | -1.6287784E-13 | 4.3963915E-14 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 8 | 1.2422264E-08 | 5.070714E-10 | -3.2671505E-10 | 2.3730773E-11 |
| 9 | -5.5363331E-11 | 5.8994028E-12 | 3.958914E-13 | -5.2542757E-14 |
| 10 | 2.2470633E-14 | -4.1664211E-15 | -4.9469722E-17 | 9.7697856E-18 |
| 11 | -6.9690143E-16 | -6.2998485E-17 | 3.2617438E-18 | -8.4650758E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.978 | mm | 0.0679 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 5.481 | mm | 0.0219 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
