# Camera lens, 9 elements, 48.52 mm, f/2.06

- lens: US10168507B2/example-4
- source: US10168507B2
- example: Example 4 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.52
- f_number: 2.06
- half_field_deg: 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 2 aspheric surfaces. The focal length is 48.52 mm at f/2.06, with a half field of 16.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.768 | 4.1 | 1.744 / 44.9 | element 1 |
| 2 | -413.561 | 0.61 | air |  |
| 3 | 25.981 | 3.64 | 1.744 / 44.9 | element 2 |
| 4 | 47.487 | 1.25 | air |  |
| 5 | infinity | 1.05 | 1.6398 / 34.5 | element 3 |
| 6 | 16.956 | 4.48 | air |  |
| 7 | infinity | 2.31 | air | stop |
| 8 | 927.947 | 3.31 | 1.4971 / 81.6 | element 4, asphere |
| 9 | -26.222 | 0.9 | air | asphere |
| 10 | -20.05 | 2.01 | 1.68893 / 31.2 | element 5 |
| 11 | 20.05 | 5.62 | 1.883 / 39.2 | element 6 |
| 12 | -25.848 | 1.8 | air |  |
| 13 | 715.279 | 0.9 | 1.48749 / 70.2 | element 7 |
| 14 | 18.627 | 9.73 | air |  |
| 15 | -164.932 | 1.18 | 1.54072 / 47.2 | element 8 |
| 16 | 24.218 | 5.97 | 1.72916 / 54.7 | element 9 |
| 17 | -44.857 | 20.28 | air |  |
| 18 | infinity | 2.85 | 1.51742 / 52.4 |  |
| 19 | infinity | 1.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 8 | 0 | 3.8301909E-05 | -3.6448618E-05 | 1.0493217E-05 | -1.0237599E-06 | -6.022444E-08 | 9.1608206E-09 | 1.1092113E-09 |
| 9 | 0 | 6.0101264E-05 | -3.5495717E-05 | 1.1205354E-05 | -1.4431655E-06 | 1.6798482E-09 | 1.1491915E-08 | 4.601869E-10 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 8 | 4.8097099E-12 | -1.3618641E-11 | -1.2798017E-12 | -5.1088995E-14 | 1.5255626E-14 | 2.1919837E-15 | 9.4267473E-17 |
| 9 | -6.2653422E-11 | -1.1066471E-11 | -2.7818743E-13 | 3.6535628E-14 | 1.3125767E-14 | 2.0008474E-16 | 1.3360421E-17 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 8 | -1.5217809E-17 | -4.1178124E-18 | 2.9826588E-19 |
| 9 | -8.9014757E-18 | -1.0615509E-18 | 9.9600882E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.52 | mm | 0.194 | printed | the lens table of Example 4 |
| bf | paraxial focus from the last surface of the table |  | 1.1 | mm | 0.051 | printed | the lens table of Example 4 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US010168507_Example04P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d12 = 1.8, 3.51; d14 = 9.73, 8.02.
