# Wide-angle lens, 7 elements, 3.11 mm, f/1.96

- lens: US9678312B2/example-5
- source: US9678312B2
- example: Example 5, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.11
- f_number: 1.96
- half_field_deg: 76.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 7 elements and 2 aspheric surfaces. The focal length is 3.11 mm at f/1.96, with a half field of
76.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 76.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.7833 | 0.8 | 1.7725 / 49.6 | element 1 |
| 2 | 3.7151 | 3.1899 | air |  |
| 3 | 21.3644 | 1.8698 | 1.95906 / 17.47 | element 2 |
| 4 | -21.3644 | 0.55 | air |  |
| 5 | 220.0266 | 2.3713 | 1.755 / 52.32 | element 3 |
| 6 | -7.7251 | -0.0499 | air |  |
| 7 | infinity | 0.5633 | air | stop |
| 8 | -7.2439 | 0.8777 | 1.95906 / 17.47 | element 4 |
| 9 | 17.5828 | 0.6134 | air |  |
| 10 | -130.5511 | 2.4601 | 1.8061 / 40.93 | element 5, asphere |
| 11 | -5.4359 | 0.1099 | air | asphere |
| 12 | 6.5358 | 3.6536 | 1.618 / 63.33 | element 6 |
| 13 | -9.0568 | 1.716 | air |  |
| 14 | -4.9511 | 0.7299 | 1.95906 / 17.47 | element 7 |
| 15 | -15.6548 | 0.4496 | air |  |
| 16 | infinity | 1.62 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.2999 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 10 | 0 | 1.496616E-03 | -8.7668176E-03 | 8.7574827E-03 | -6.3226276E-03 | 1.8368227E-03 | -3.3370826E-04 | 3.0782785E-04 |
| 11 | 0 | 9.7795278E-04 | -3.6607876E-03 | 3.3265545E-03 | -1.9488205E-03 | 3.664982E-04 | 7.0645874E-05 | -2.4195792E-05 |

| surface | A10 | A11 |
|---|---|---|
| 10 | -2.0306272E-04 | 3.8711819E-05 |
| 11 | -8.3116393E-06 | 2.2582359E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.11 | mm | 0.0124 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.82 | mm | 0.00728 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
