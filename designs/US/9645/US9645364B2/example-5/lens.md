# Wide-angle lens, 11 elements, 1 mm, f/2.55

- lens: US9645364B2/example-5
- source: US9645364B2
- example: Example 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.55
- half_field_deg: 92.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 11 elements with spherical surfaces only. The focal length is 1 mm at f/2.55, with a half field
of 92.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 92.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.4534 | 0.6434 | 1.90366 / 31.31 | element 1 |
| 2 | 3.5169 | 1.3549 | air |  |
| 3 | 9.3471 | 0.2872 | 1.85026 / 32.27 | element 2 |
| 4 | 2.3994 | 1.5916 | air |  |
| 5 | -7.0031 | 0.2863 | 1.618 / 63.33 | element 3 |
| 6 | 3.8852 | 0.9849 | air |  |
| 7 | 16.8393 | 1.3167 | 1.80518 / 25.42 | element 4 |
| 8 | -7.7258 | 0.0956 | air |  |
| 9 | 6.8951 | 1.072 | 1.8061 / 40.93 | element 5 |
| 10 | -6.8951 | 0.6424 | air |  |
| 11 | -4.9662 | 0.2862 | 1.6968 / 55.53 | element 6 |
| 12 | -1207.2236 | 0.7483 | air |  |
| 13 | infinity | 0.0358 | air | stop |
| 14 | 32.5751 | 0.2531 | 1.5168 / 64.2 | element 7 |
| 15 | 4.0774 | 0.0358 | air |  |
| 16 | 4.0152 | 1.0906 | 1.437 / 95.1 | element 8 |
| 17 | -1.3191 | 0.2997 | 1.84666 / 23.78 | element 9 |
| 18 | -1.9817 | 0.0715 | air |  |
| 19 | 3.9926 | 1.0459 | 1.84666 / 23.78 | element 10 |
| 20 | 1.8223 | 1.0731 | 1.618 / 63.33 | element 11 |
| 21 | -7.1594 | 0.1788 | air |  |
| 22 | infinity | 0.5365 | 1.5168 / 64.2 |  |
| 23 | infinity | 1.8311 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.36 | mm | 0.00944 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
