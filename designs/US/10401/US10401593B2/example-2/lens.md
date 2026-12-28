# Camera lens, 9 elements, 12.002 mm, f/1.8

- lens: US10401593B2/example-2
- source: US10401593B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.002
- f_number: 1.8
- half_field_deg: 25.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and one aspheric surface. The focal length is 12.002 mm at f/1.8, with a half field of 25.5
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
- Half field: 25.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.25388 | 3 | 1.51999 / 64.23 | element 1 |
| 2 | 9.43714 | 2.278 | air |  |
| 3 | 20.37355 | 2.126 | 1.58313 / 59.42 | element 2 |
| 4 | 8.15496 | 5.284 | air | asphere |
| 5 | 24.96303 | 4.552 | 1.85001 / 43 | element 3 |
| 6 | -16.62318 | 1.01 | 1.72822 / 28.59 | element 4 |
| 7 | -65.60211 | 8 | air |  |
| 8 | infinity | 2.5 | air | stop |
| 9 | 26.07073 | 3.65 | 1.84999 / 43 | element 5 |
| 10 | -67.13297 | 1.742 | air |  |
| 11 | 104.2168 | 1 | 1.62966 / 35.03 | element 6 |
| 12 | 12.90869 | 1.479 | air |  |
| 13 | infinity | 4.417 | 1.618 / 63.33 | element 7 |
| 14 | -8.52855 | 1 | 1.85001 / 22.5 | element 8 |
| 15 | -17.95176 | 0.1 | air |  |
| 16 | 33.78051 | 2.87 | 1.85001 / 43 | element 9 |
| 17 | -75.25912 | 5 | air |  |
| 18 | infinity | 1 | 1.51633 / 64.14 |  |
| 19 | infinity | 8.094 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -1.3877788E-18 | -4.7679435E-04 | 4.1230958E-04 | -2.2053568E-04 | 3.9608592E-05 | 6.6325205E-06 | -3.4581194E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 4 | 1.2937775E-07 | 1.1466528E-07 | -1.1972444E-08 | -2.0267559E-09 | 3.0383946E-10 | 2.0106321E-11 | -3.8615337E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 4 | -1.0591085E-13 | 2.4952229E-14 | 2.3109395E-16 | -6.5102833E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.002 | mm | 0.048 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
