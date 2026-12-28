# Camera lens, 9 elements, 36.267 mm, f/2.09

- lens: US9671594B2/example-5
- source: US9671594B2
- example: Example 5, TABLE-US-00009 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.267
- f_number: 2.09
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 4 aspheric surfaces. The focal length is 36.267 mm at f/2.09, with a half field of 23
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.89272 | 2.75 | 1.883 / 40.76 | element 1 |
| 2 | 187.96992 | 0.1 | air |  |
| 3 | 26.01558 | 4.135 | 1.755 / 52.32 | element 2 |
| 4 | -609.75609 | 1.551 | 1.89286 / 20.36 | element 3 |
| 5 | 89.28571 | 3.543 | air |  |
| 6 | -125 | 0.8 | 1.755 / 52.32 | element 4 |
| 7 | 18.96981 | 5.772 | air |  |
| 8 | infinity | 4.78 | air | stop |
| 9 | 61.55661 | 3.125 | 1.61881 / 63.85 | element 5, asphere |
| 10 | -30.91112 | 0.216 | air | asphere |
| 11 | -37.61021 | 4.385 | 1.7725 / 49.6 | element 6 |
| 12 | -11.38591 | 0.86 | 1.60342 / 38.03 | element 7 |
| 13 | 27.78179 | 6.012 | 1.7725 / 49.6 | element 8 |
| 14 | -27.78179 | 5.525 | air |  |
| 15 | -14.20456 | 1.35 | 1.51633 / 64.06 | element 9, asphere |
| 16 | -50.66726 | 8.877 | air | asphere |
| 17 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 18 | infinity | 1.788 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 9 | -1.04748686 | 1.0115006E-18 | -1.3165124E-04 | 1.9864048E-04 | -1.5592018E-04 | 5.0969227E-05 | -3.790189E-06 | -1.5179938E-06 |
| 10 | -0.54007933 | 7.4014868E-18 | -1.0591723E-04 | 2.7139082E-04 | -2.8360138E-04 | 1.4382447E-04 | -3.2893345E-05 | -2.8480353E-07 |
| 15 | -2.6703883 | -2.9240442E-18 | 1.5654574E-05 | 2.1066661E-04 | -9.2741652E-05 | 1.1173554E-05 | 2.0039629E-06 | -6.6806357E-07 |
| 16 | 9.635854 | -5.8480884E-18 | 2.2881974E-04 | 5.0544435E-05 | -3.3960467E-05 | 7.1920359E-06 | -5.9870083E-07 | -1.0519012E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 9 | 2.5889922E-07 | -2.1719047E-08 | 1.6925321E-08 | -1.9875429E-09 | -9.1466118E-10 | 1.8614035E-10 | 8.8499641E-12 |
| 10 | 1.6919426E-06 | -2.2945813E-07 | -2.9769481E-08 | 8.4684337E-09 | 8.2910612E-11 | -1.4963737E-10 | 5.1515639E-12 |
| 15 | 2.2249742E-08 | 1.210447E-08 | -1.3857419E-09 | -5.84786E-11 | 1.9301318E-11 | -7.8989253E-13 | -9.3856176E-14 |
| 16 | 3.3951885E-08 | -1.4624426E-09 | -5.7559375E-10 | 6.9003672E-11 | 3.400972E-12 | -8.9320518E-13 | 1.0615972E-14 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 9 | -4.1551719E-12 | 1.298453E-13 | 2.9156959E-14 | -1.8838649E-15 |
| 10 | 1.4242084E-12 | -8.5006961E-14 | -5.8470074E-15 | 4.4741056E-16 |
| 15 | 1.0595178E-14 | -8.4857606E-17 | -3.5453016E-17 | 1.4314625E-18 |
| 16 | 4.9447358E-15 | -1.8698012E-16 | -1.0053299E-17 | 5.2516586E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.267 | mm | 0.145 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
