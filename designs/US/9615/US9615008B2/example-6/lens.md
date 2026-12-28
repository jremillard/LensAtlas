# Wide-angle lens, 8 elements, 3.53 mm, f/2.44

- lens: US9615008B2/example-6
- source: US9615008B2
- example: Example 6, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.53
- f_number: 2.44
- half_field_deg: 56.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the same". It has 8 elements and 4 aspheric surfaces. The focal length is 3.53 mm at
f/2.44, with a half field of 56.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.8116 | 1.2 | 1.6516 / 58.55 | element 1 |
| 2 | 3.6107 | 1.2 | air |  |
| 3 | 8.9516 | 1.09 | 1.816 / 46.62 | element 2 |
| 4 | 3.1995 | 1.6 | air |  |
| 5 | -11.4859 | 1.31 | 1.92286 / 18.9 | element 3 |
| 6 | -7.8453 | 0.5 | air |  |
| 7 | 9.6912 | 1 | 1.92286 / 18.9 | element 4 |
| 8 | 5.6069 | 0.2 | air |  |
| 9 | 4.4446 | 2.2 | 1.618 / 63.33 | element 5, asphere |
| 10 | -4.8024 | 2.07 | air | asphere |
| 11 | infinity | 1.57 | air | stop |
| 12 | 35.659 | 1.3 | 1.6516 / 58.55 | element 6 |
| 13 | -6.4448 | 0.51 | air |  |
| 14 | -3.4901 | 0.89 | 1.92286 / 18.9 | element 7 |
| 15 | -7.5187 | 0.35 | air |  |
| 16 | 8.4389 | 1.2 | 1.7725 / 49.6 | element 8, asphere |
| 17 | 26.3446 | 0.5 | air | asphere |
| 18 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 19 | infinity | 1.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -1.68190007 | 2.0245006E-04 | -2.5975151E-04 | 5.4126102E-05 | -6.0807833E-06 |
| 10 | -1.10259789 | -1.1440198E-03 | -1.8507498E-05 | 5.8756545E-06 | -2.2579352E-06 |
| 16 | -0.09822808 | -1.1399164E-05 | 8.9973033E-06 | -4.6020249E-07 | -6.7417324E-08 |
| 17 | 24.628238 | 1.5338862E-04 | -1.2230657E-05 | -2.9515004E-07 | -8.7710904E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.53 | mm | 0.0141 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.56 | mm | 0.0102 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
