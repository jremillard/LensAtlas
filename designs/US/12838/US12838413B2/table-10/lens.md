# Wide-angle lens, 7 elements, 5.7 mm, f/1.8

- lens: US12838413B2/table-10
- source: US12838413B2
- example: Table 10, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.7
- f_number: 1.8
- half_field_deg: 49.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Lens assembly". It has 7
elements and 4 aspheric surfaces. The focal length is 5.7 mm at f/1.8, with a half field of 49.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.64 | 1.49 | 1.77 / 49.5 | element 1, asphere |
| 2 | 4.07 | 5.56 | air | asphere |
| 3 | -17.66 | 5.81 | 1.81 / 41 | element 2 |
| 4 | -14.07 | 0.54 | air |  |
| 5 | 20.52 | 4.58 | 1.52 / 64.2 | element 3 |
| 6 | 12.23 | 2.23 | air |  |
| 7 | 17.92 | 4.47 | 1.73 / 54.7 | element 4 |
| 8 | -17.92 | 0.2 | air |  |
| 9 | infinity | 2.11 | air | stop |
| 10 | 10.81 | 4.2 | 1.57 / 71.3 | element 5 |
| 11 | -10.81 | 0.6 | 1.74 / 27.8 | element 6 |
| 12 | 8.22 | 2.32 | air |  |
| 13 | 12.37 | 3.5 | 1.59 / 67 | element 7, asphere |
| 14 | -12.05 | 4 | air | asphere |
| 15 | infinity | 0.3 | 1.52 / 64.2 |  |
| 16 | infinity | 1.77 | air |  |
| 17 | infinity | 0.5 | 1.52 / 64.2 |  |
| 18 | infinity | 0.44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -1.32 | -5.64E-04 | 3.37E-06 | -1.02E-08 |
| 2 | -1 | 9.12E-05 | -5.45E-06 | -1.8E-08 |
| 13 | -1.5 | -1.99E-05 | 1.61E-06 | -6.28E-08 |
| 14 | -8.42 | -3.04E-04 | 6.2E-06 | -1.5E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.7 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.862 | mm | 0.0709 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 49.274 | mm | 0.394 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -71.899 | mm | 0.575 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12.893 | mm | 0.103 | printed | TABLE-US-00010 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 10.174 | mm | 0.0814 | printed | TABLE-US-00010 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.144 | mm | 0.0492 | printed | TABLE-US-00010 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 10.88 | mm | 0.087 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, back
  focus.
- **Doubtful value** `f_element6` (calculated -6.22648): nd printed to only two decimals (1.74) and
  values rounded, about 1.3% off.
