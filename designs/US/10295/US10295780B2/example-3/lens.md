# Telephoto lens, 15 elements, 77.81 mm, f/2.89

- lens: US10295780B2/example-3
- source: US10295780B2
- example: Example 3, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 77.81
- f_number: 2.89
- half_field_deg: 10.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 15 elements and 3 aspheric surfaces. The focal length is 77.81 mm at f/2.89, with a half field
of 10.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.7575 | 4.5 | 1.6968 / 55.53 | element 1 |
| 2 | -120.7575 | 0.1 | air |  |
| 3 | 58.3491 | 5.5 | 1.53775 / 74.7 | element 2 |
| 4 | -174.9576 | 1.26 | air |  |
| 5 | -81.9914 | 1.1 | 1.6727 / 32.1 | element 3 |
| 6 | 32.3155 | 2.66 | air |  |
| 7 | 28.4881 | 5.65 | 1.61881 / 63.85 | element 4, asphere |
| 8 | -82.19 | 1.97 | air |  |
| 9 | -110.6367 | 1.35 | 1.58313 / 59.46 | element 5, asphere |
| 10 | 23.5492 | 2.5 | air | asphere |
| 11 | 170.7533 | 0.89 | 1.883 / 40.76 | element 6 |
| 12 | 19.3272 | 5 | 2.00069 / 25.46 | element 7 |
| 13 | 74.5524 | 17.52 | air |  |
| 14 | infinity | 24.36 | air | stop |
| 15 | 94.91 | 4.2 | 1.43875 / 94.94 | element 8 |
| 16 | -41.8106 | 0.1 | air |  |
| 17 | 41.8701 | 6 | 1.497 / 81.54 | element 9 |
| 18 | -28.8418 | 0.95 | 1.74077 / 27.79 | element 10 |
| 19 | -60.5507 | 6.56 | air |  |
| 20 | -54.6766 | 3.65 | 1.92119 / 23.96 | element 11 |
| 21 | -22.3693 | 0.96 | 1.697 / 48.52 | element 12 |
| 22 | 26.2331 | 3.84 | air |  |
| 23 | 38.4822 | 4.2 | 1.91082 / 35.25 | element 13 |
| 24 | -194.4411 | 1.01 | air |  |
| 25 | -76.3139 | 4.43 | 1.883 / 40.76 | element 14 |
| 26 | -32.0676 | 1.01 | 1.80809 / 22.76 | element 15 |
| 27 | 190.9022 | 26.56 | air |  |
| 28 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 7 | 0 | -3.400629E-06 | -1.8603345E-08 | 3.6505007E-10 | -4.9201953E-12 | 4.0232261E-14 | -1.9651082E-16 | 5.2512795E-19 |
| 9 | 0 | -1.4025164E-05 | -2.5559372E-08 | 3.9882976E-09 | -7.2989117E-11 | 7.0785694E-13 | -4.0330754E-15 | 1.2804472E-17 |
| 10 | 0 | -1.7083985E-05 | -2.0556256E-07 | 9.5584679E-09 | -1.7322201E-10 | 1.7739436E-12 | -1.0806291E-14 | 3.6950285E-17 |

| surface | A18 |
|---|---|
| 7 | -5.9180911E-22 |
| 9 | -1.7268578E-20 |
| 10 | -5.3825936E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 77.81 | mm | 0.311 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
