# Camera lens, 15 elements, 1 mm, f/2.1

- lens: US9164261B2/example-1
- source: US9164261B2
- example: Example 1, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.1
- half_field_deg: 44.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Super wide angle lens and imaging apparatus".
It has 15 elements with spherical surfaces only. The focal length is 1 mm at f/2.1, with a half
field of 44.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.600183 | 0.4042 | 1.51633 / 64.14 | element 1 |
| 2 | 35.792879 | 0.0085 | air |  |
| 3 | 2.403558 | 0.1024 | 1.85026 / 32.27 | element 2 |
| 4 | 1.239689 | 0.3099 | air |  |
| 5 | 3.025693 | 0.0808 | 1.84666 / 23.78 | element 3 |
| 6 | 1.273261 | 0.3711 | air |  |
| 7 | -4.445421 | 0.0808 | 1.62041 / 60.29 | element 4 |
| 8 | 2.332049 | 0.1228 | air |  |
| 9 | 4.107706 | 1.7626 | 1.68893 / 31.07 | element 5 |
| 10 | -3.702201 | 0.1561 | air |  |
| 11 | 2.19415 | 0.0737 | 1.48749 / 70.23 | element 6 |
| 12 | 3.552393 | 0.1561 | air |  |
| 13 | 4.578686 | 0.6465 | 1.51633 / 64.14 | element 7 |
| 14 | 2147.483648 | 0.1888 | air |  |
| 15 | infinity | 0.2694 | air | stop |
| 16 | -1.391491 | 0.0885 | 1.804 / 46.57 | element 8 |
| 17 | 2.044073 | 0.3734 | 1.62004 / 36.26 | element 9 |
| 18 | -1.630268 | 0.0108 | air |  |
| 19 | 2.215166 | 0.322 | 1.497 / 81.54 | element 10 |
| 20 | -2.265067 | 0.3568 | air |  |
| 21 | 1.399844 | 0.3988 | 1.497 / 81.54 | element 11 |
| 22 | -2.071879 | 0.0566 | 1.834 / 37.16 | element 12 |
| 23 | -12.803637 | 0.1183 | air |  |
| 24 | 2.237745 | 0.0637 | 1.80518 / 25.42 | element 13 |
| 25 | 0.975693 | 0.0931 | air |  |
| 26 | 1.642177 | 0.5306 | 1.58913 / 61.14 | element 14 |
| 27 | -1.07296 | 0.0636 | 1.8044 / 39.59 | element 15 |
| 28 | 133.449185 | 0.2694 | air |  |
| 29 | infinity | 0.1239 | 1.51633 / 64.14 |  |
| 30 | infinity | 0.9819 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
