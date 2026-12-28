# Camera lens, 10 elements, 17.643 mm, f/2.88

- lens: US10698182B2/example-8
- source: US10698182B2
- example: Example 8, TABLE-US-00022 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.643
- f_number: 2.88
- half_field_deg: 43.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements and 4 aspheric surfaces. The focal length is 17.643 mm at f/2.88, with a half field of
43.4 degrees.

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
- Half field: 43.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.75472 | 1 | 1.66045 / 61.04 | element 1 |
| 2 | 11.49413 | 4.78 | air |  |
| 3 | 48.60231 | 1.8 | 1.5168 / 64.2 | element 2, asphere |
| 4 | 24.94617 | 3.1 | air | asphere |
| 5 | -250.05626 | 1.51 | 1.61789 / 33.79 | element 3 |
| 6 | 12.6178 | 4 | 1.883 / 39.22 | element 4 |
| 7 | -39.45585 | 4.1 | air |  |
| 8 | infinity | 5.4 | air | stop |
| 9 | -18.94761 | 2.385 | 1.84887 / 40.12 | element 5, asphere |
| 10 | -17.07701 | 0.299 | air | asphere |
| 11 | infinity | 3.719 | 1.76797 / 51.2 | element 6 |
| 12 | -13.34343 | 0.78 | 1.68661 / 30.96 | element 7 |
| 13 | 207.84852 | 4.197 | 1.83481 / 42.74 | element 8 |
| 14 | -14.20708 | 2 | air |  |
| 15 | -19.37055 | 0.54 | 1.69895 / 30.13 | element 9 |
| 16 | 21.32206 | 6.193 | air |  |
| 17 | 43.34796 | 7 | 1.5168 / 64.2 | element 10 |
| 18 | -25.29351 | 10.997 | air |  |
| 19 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 20 | infinity | 1.003 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.0899781E-03 | -1.1601299E-03 | 5.7891615E-04 | -1.3169746E-04 | -6.5020957E-07 | 6.2744704E-06 | -8.3613733E-07 |
| 4 | 0 | 4.2149505E-19 | -2.118212E-04 | 2.1444745E-04 | -8.2732757E-05 | 7.6242828E-06 | 3.4310339E-06 | -8.4568197E-07 |
| 9 | 0 | 2.5097885E-05 | -6.5961159E-05 | -4.9731256E-05 | 3.3966323E-05 | -3.7526359E-06 | -2.6205682E-06 | 6.6596069E-07 |
| 10 | 0 | 3.5069803E-04 | -1.5345587E-04 | 9.5793978E-06 | 3.9655057E-05 | -1.0122189E-05 | -2.5925373E-06 | 1.2399406E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -9.3154238E-08 | 2.6899297E-08 | -1.8691629E-10 | -3.5461471E-10 | 1.7380701E-11 | 2.1322335E-12 | -1.5579344E-13 |
| 4 | -2.5905853E-08 | 2.4594626E-08 | -1.0866469E-09 | -3.2952405E-10 | 2.6499804E-11 | 2.0638111E-12 | -2.2110109E-13 |
| 9 | 1.0781955E-07 | -4.8717592E-08 | -8.5452712E-10 | 1.9054152E-09 | -9.3298676E-11 | -3.9897542E-11 | 2.4632314E-12 |
| 10 | 5.5757464E-08 | -7.5909048E-08 | 2.8102038E-09 | 2.6373576E-09 | -2.109967E-10 | -5.2962674E-11 | 5.6190469E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -4.7119918E-15 | 4.3339024E-16 | 0 | 0 |
| 4 | -4.6992785E-15 | 6.4115039E-16 | 0 | 0 |
| 9 | 4.9122455E-13 | 5.1773981E-14 | -2.3771754E-14 | 1.5623062E-15 |
| 10 | 5.6554107E-13 | -6.8327638E-14 | -2.646429E-15 | 3.3112372E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.643 | mm | 0.0706 | printed | TABLE-US-00022 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 13.88 | mm | 0.0555 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
