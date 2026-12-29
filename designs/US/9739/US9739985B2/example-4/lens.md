# Wide-angle lens, 11 elements, 8.15 mm, f/2.19

- lens: US9739985B2/example-4
- source: US9739985B2
- example: Example 4, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.15
- f_number: 2.19
- half_field_deg: 54.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Projection lens and projection display
apparatus". It has 11 elements and 3 aspheric surfaces. The focal length is 8.15 mm at f/2.19, with
a half field of 54.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 54.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1446.268 | 4.5 | 1.491 / 57.58 | element 1, asphere |
| 2 | 46.489 | 32.1 | air | asphere |
| 3 | -402.695 | 2.5 | 1.68893 / 31.07 | element 2 |
| 4 | 22.616 | 12.13 | air |  |
| 5 | -46.728 | 2.01 | 1.63854 / 55.38 | element 3 |
| 6 | 38.673 | 12 | 1.62004 / 36.26 | element 4 |
| 7 | -50.526 | 45.8 | air |  |
| 8 | 30.715 | 4.19 | 1.84666 / 23.78 | element 5 |
| 9 | -59.607 | 0.75 | air |  |
| 10 | -34.061 | 1.2 | 1.83481 / 42.73 | element 6 |
| 11 | 35.258 | 2.47 | air |  |
| 12 | 22.215 | 10.7 | 1.51742 / 52.43 | element 7 |
| 13 | -20.645 | 0.25 | 1.52516 / 53.74 | element 8 |
| 14 | -20.645 | 4.07 | air | asphere |
| 15 | -26.387 | 1.51 | 1.84666 / 23.78 | element 9 |
| 16 | 17.957 | 12.56 | 1.497 / 81.54 | element 10 |
| 17 | -28.714 | 0.2 | air |  |
| 18 | 33.412 | 8.61 | 1.48749 / 70.23 | element 11 |
| 19 | -54.179 | 12.05 | air |  |
| 20 | infinity | 26.3 | 1.5168 / 64.2 |  |
| 21 | infinity | -0.0604 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -784472.13 | 5.0285803E-04 | -1.4433391E-05 | -2.6410952E-07 | 3.1997209E-08 | -1.3128049E-09 | 5.5924347E-11 | -2.1997314E-12 |
| 2 | -0.45285529 | 5.7909912E-04 | -3.1321963E-05 | 1.4510267E-06 | -6.2920446E-08 | 1.0277511E-09 | -1.515555E-12 | 2.4293178E-12 |
| 14 | -0.3774539 | -1.8262067E-05 | 3.0902955E-05 | -6.1428217E-07 | -1.6935439E-06 | 8.4898847E-07 | -1.9666026E-07 | 2.6484703E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.1740194E-14 | -1.1860878E-15 | 1.4932789E-17 | -9.217884E-20 | -3.655482E-22 | 1.0262388E-23 | -5.0941991E-26 |
| 2 | -1.0773698E-13 | 1.4209462E-16 | 3.8261978E-17 | 2.0718695E-19 | -2.0437031E-20 | 1.9521064E-22 | -2.4341327E-25 |
| 14 | -2.2684104E-09 | 1.4282048E-10 | -8.6986473E-12 | 5.0846322E-13 | -1.7859718E-14 | 1.1108696E-16 | 6.8961665E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.15 | mm | 0.0326 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 29.33 | mm | 0.117 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 54.7 deg | 11.54 | mm | 0.231 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
