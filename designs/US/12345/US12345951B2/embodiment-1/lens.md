# Wide-angle lens, 8 elements, 3.35 mm, f/2

- lens: US12345951B2/embodiment-1
- source: US12345951B2
- example: Embodiment 1, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.35
- f_number: 2
- half_field_deg: 91
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Wide-angle lens assembly".
It has 8 elements and 2 aspheric surfaces. The focal length is 3.35 mm at f/2, with a half field of
91 degrees.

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
- Half field: 91 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.87 | 0.5 | 1.77 / 50 | element 1 |
| 2 | 5.64 | 2.42 | air |  |
| 3 | 10.05 | 0.5 | 1.5 / 80 | element 2 |
| 4 | 3.77 | 4.29 | air |  |
| 5 | -6.01 | 1.41 | 1.5 / 90 | element 3 |
| 6 | -11.62 | 0.1 | air |  |
| 7 | 90.51 | 1.94 | 1.8 / 26 | element 4 |
| 8 | -12.95 | 0.55 | air |  |
| 9 | infinity | 0.66 | air | stop |
| 10 | 12.42 | 2.5 | 1.5 / 90 | element 5 |
| 11 | -12.42 | 0.38 | air |  |
| 12 | 10.44 | 1.95 | 1.6 / 70 | element 6 |
| 13 | -19.43 | 0.44 | air |  |
| 14 | -14.3 | 0.53 | 2 / 18 | element 7 |
| 15 | 14.3 | 1.32 | air |  |
| 16 | 11.25 | 2.38 | 1.8 / 50 | element 8, asphere |
| 17 | -16.25 | 5.63 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | -0.426 | -5.5E-04 | 1.34E-05 | -4.15E-07 |
| 17 | 0.454 | 2.82E-04 | 5.62E-06 | -1.51E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.35 | mm | 0.0134 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -10.86 | mm | 0.0869 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.35 | mm | 0.0988 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -27.12 | mm | 0.217 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.18 | mm | 0.113 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 12.82 | mm | 0.103 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 11.57 | mm | 0.0926 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -7.01 | mm | 0.0561 | printed | TABLE-US-00009 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 8.61 | mm | 0.0689 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `f_element7` (calculated -7.08436): printed -7.01 vs -7.084 from the table;
  index 2.00 / 18.00 is a coarsely rounded value.
