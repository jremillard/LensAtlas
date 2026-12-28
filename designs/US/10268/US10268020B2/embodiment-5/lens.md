# Wide-angle lens, 5 elements, 3.17 mm, f/1.8

- lens: US10268020B2/embodiment-5
- source: US10268020B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.17
- f_number: 1.8
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 5 elements and 4 aspheric surfaces. The focal length is 3.17 mm at f/1.8,
with a half field of 90 degrees.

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
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.46307652 | 5.276 | 1.618 / 49.82 | element 1 |
| 2 | 8.949930796 | 4.791 | air |  |
| 3 | -22.26467862 | 1.929 | 1.565 / 54.5 | element 2, asphere |
| 4 | 5.000532284 | 1.974 | air | asphere |
| 5 | 16.61487319 | 18.633 | 2.003 / 19.32 | element 3 |
| 6 | 16.65021415 | 0.415 | air |  |
| 7 | infinity | -0.365 | air | stop |
| 8 | 7.33612703 | 5.57 | 1.565 / 58 | element 4, asphere |
| 9 | -16.77952471 | 0.05 | air | asphere |
| 10 | 25.60485604 | 3.58 | 1.497 / 81.61 | element 5 |
| 11 | -7.13360023 | 1 | air |  |
| 12 | infinity | 0.85 | 1.517 / 64.13 |  |
| 13 | infinity | 8.293 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 1.412702 | -1.310044E-05 | -1.743499E-07 | 3.041586E-08 | -3.048822E-10 |
| 4 | -0.6312456 | -2.630883E-04 | -1.406703E-05 | 6.508433E-07 | -9.544976E-09 |
| 8 | -6.591778 | 1.398254E-03 | -6.023888E-05 | 1.549019E-06 | -5.230985E-09 |
| 9 | 3.877982 | 9.226124E-04 | 1.819351E-05 | 1.157972E-07 | -6.752057E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.1702 | mm | 0.0127 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -17.396 | mm | 0.139 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.023 | mm | 0.0562 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 29.06 | mm | 0.232 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.827 | mm | 0.0786 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 11.623 | mm | 0.093 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated 29.449): the patent's reference wavelength is 555 nm,
  the table's indices are d-line; about 1% difference for this high-dispersion element.
