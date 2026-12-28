# Wide-angle lens, 7 elements, 3.4 mm, f/1.98

- lens: US9678312B2/example-2
- source: US9678312B2
- example: Example 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.4
- f_number: 1.98
- half_field_deg: 64.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 7 elements and 2 aspheric surfaces. The focal length is 3.4 mm at f/1.98, with a half field of
64.3 degrees.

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
- Half field: 64.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.8051 | 0.89 | 1.7725 / 49.6 | element 1 |
| 2 | 3.6466 | 2.8 | air |  |
| 3 | 20.1911 | 1.88 | 1.95906 / 17.47 | element 2 |
| 4 | -20.1911 | 0.59 | air |  |
| 5 | 70.2852 | 2.54 | 1.755 / 52.32 | element 3 |
| 6 | -7.4778 | -0.065 | air |  |
| 7 | infinity | 0.4 | air | stop |
| 8 | -6.6628 | 0.8 | 1.95906 / 17.47 | element 4 |
| 9 | 17.9478 | 0.615 | air |  |
| 10 | -130.3315 | 2.9 | 1.8061 / 40.93 | element 5, asphere |
| 11 | -5.6039 | 0.38 | air | asphere |
| 12 | 5.8416 | 3.4 | 1.618 / 63.33 | element 6 |
| 13 | -15.5255 | 1.8 | air |  |
| 14 | -5.4343 | 1.04 | 1.95906 / 17.47 | element 7 |
| 15 | -15.0563 | 1.132 | air |  |
| 16 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.3001 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 10 | 0 | 2.7342406E-03 | -7.0495812E-03 | 6.5596899E-03 | -4.9972386E-03 | 1.9475025E-03 | -4.1777476E-04 | 2.3569638E-04 |
| 11 | 0 | 1.4219633E-03 | -1.962186E-03 | 1.1927854E-03 | -6.5437782E-04 | 1.556015E-04 | 1.3219287E-05 | -1.0691312E-05 |

| surface | A10 | A11 |
|---|---|---|
| 10 | -1.6651449E-04 | 3.5311677E-05 |
| 11 | -1.3601172E-06 | 5.291666E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.7 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
