# Wide-angle lens, 7 elements, 2.2 mm, f/1.89

- lens: US11422339B2/table-3
- source: US11422339B2
- example: Table 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.2
- f_number: 1.89
- half_field_deg: 85
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system".
It has 7 elements with spherical surfaces only. The focal length is 2.2 mm at f/1.89, with a half
field of 85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.5 | 1.05 | 1.531 / 55.7 | element 1 |
| 2 | 3.326 | 2.25 | air |  |
| 3 | -124.873 | 0.75 | 1.544 / 56 | element 2 |
| 4 | 2.858 | 0.817 | air |  |
| 5 | 6.939 | 3.4 | 1.632 / 23 | element 3 |
| 6 | -8.216 | 0.22 | air |  |
| 7 | -9.43 | 0.95 | 1.632 / 23 | element 4 |
| 8 | 6.512 | 0.14 | air |  |
| 9 | infinity | 0.2 | air | stop |
| 10 | 5.951 | 2.151 | 1.531 / 55.7 | element 5 |
| 11 | -4.672 | 0.1 | air |  |
| 12 | 3.748 | 2.642 | 1.531 / 55.7 | element 6 |
| 13 | -3.305 | 0.1 | air |  |
| 14 | -2.874 | 0.95 | 1.632 / 23 | element 7 |
| 15 | -11.78 | 1 | air |  |
| 16 | infinity | 0.8 | 1.517 / 64.1 |  |
| 17 | infinity | 1.926 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.218 | mm | 0.0657 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.125 | mm | 0.041 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.519 | mm | 0.0522 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.957 | mm | 0.0477 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.801 | mm | 0.0304 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -6.274 | mm | 0.0502 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  radii, refractive indices, Abbe numbers, thicknesses, distance to the image.
- S5, S6, S13 and S15 are marked aspherical but the patent prints no coefficients for them, so they
  are spheres here and the image is not sharp as traced. The last distance 1.926 is the printed one
  (it closes the stated total length 19.446).
