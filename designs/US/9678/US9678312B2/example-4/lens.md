# Wide-angle lens, 7 elements, 3.4 mm, f/1.96

- lens: US9678312B2/example-4
- source: US9678312B2
- example: Example 4, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.4
- f_number: 1.96
- half_field_deg: 62.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 7 elements and 2 aspheric surfaces. The focal length is 3.4 mm at f/1.96, with a half field of
62.3 degrees.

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
- Half field: 62.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.8076 | 0.8701 | 1.7725 / 49.6 | element 1 |
| 2 | 3.6816 | 2.7626 | air |  |
| 3 | 19.6892 | 1.9233 | 1.95906 / 17.47 | element 2 |
| 4 | -19.6892 | 0.5501 | air |  |
| 5 | 81.4676 | 2.4961 | 1.755 / 52.32 | element 3 |
| 6 | -7.4684 | -0.0499 | air |  |
| 7 | infinity | 0.4502 | air | stop |
| 8 | -6.7488 | 0.78 | 1.95906 / 17.47 | element 4 |
| 9 | 18.1462 | 0.6157 | air |  |
| 10 | -137.5217 | 2.9412 | 1.8061 / 40.93 | element 5, asphere |
| 11 | -5.5706 | 0.5 | air | asphere |
| 12 | 5.8894 | 3.4501 | 1.618 / 63.33 | element 6 |
| 13 | -15.9126 | 1.7246 | air |  |
| 14 | -5.59 | 0.9976 | 1.95906 / 17.47 | element 7 |
| 15 | -15.1475 | 1.0924 | air |  |
| 16 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.3001 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 10 | 0 | 2.8831052E-03 | -7.1809426E-03 | 6.7052838E-03 | -5.1981745E-03 | 2.0532315E-03 | -4.3760618E-04 | 2.4653023E-04 |
| 11 | 0 | 1.539171E-03 | -1.9822331E-03 | 1.1596127E-03 | -6.5185682E-04 | 1.5973244E-04 | 1.3147016E-05 | -1.0955129E-05 |

| surface | A10 | A11 |
|---|---|---|
| 10 | -1.7726863E-04 | 3.7952181E-05 |
| 11 | -1.3564238E-06 | 5.3489527E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.66 | mm | 0.00664 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
