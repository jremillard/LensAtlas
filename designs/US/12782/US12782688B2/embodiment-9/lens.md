# Wide-angle lens, 9 elements, 5.86 mm, f/1.72

- lens: US12782688B2/embodiment-9
- source: US12782688B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.86
- f_number: 1.72
- half_field_deg: 55.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN INDUSTRIAL OPTICS CO., LTD. from the patent "Imaging optical lens
assembly, image capturing unit and electronic device". It has 9 elements and 8 aspheric surfaces.
The focal length is 5.86 mm at f/1.72, with a half field of 55.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 626.6294 | 0.95 | 1.497 / 81.6 | element 1 |
| 2 | 4.9229 | 2.035 | air |  |
| 3 | -17.539 | 1.386 | 1.697 / 16.3 | element 2, asphere |
| 4 | -44.7157 | 0.616 | air | asphere |
| 5 | infinity | 1.123 | air | stop |
| 6 | -21.2007 | 0.95 | 1.805 / 25.5 | element 3 |
| 7 | -17.9661 | 0.989 | air |  |
| 8 | -596.2368 | 2.023 | 1.804 / 46.6 | element 4 |
| 9 | -9.434 | -1.301 | air |  |
| 10 | infinity | 3.016 | air |  |
| 11 | 51.5607 | 2.2 | 1.697 / 55.5 | element 5 |
| 12 | -15.7383 | 0.768 | air |  |
| 13 | 22.5987 | 4.349 | 1.544 / 56 | element 6, asphere |
| 14 | -6.4307 | 0.03 | 1.485 / 53.2 | element 7, asphere |
| 15 | -6.4307 | 1.233 | 1.697 / 16.3 | element 8, asphere |
| 16 | 72.9371 | 2.288 | air | asphere |
| 17 | 7.0747 | 1.5 | 1.656 / 21.3 | element 9, asphere |
| 18 | 7.7623 | 1 | air | asphere |
| 19 | infinity | 0.9 | 1.517 / 64.2 |  |
| 20 | infinity | 0.937 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 24.6982 | 7.373E-04 | 2.556E-04 | -8.671E-05 | 1.661E-05 | -1.689E-06 | 8.538E-08 | -1.551E-09 |
| 4 | -90 | 8.338E-04 | 3.646E-04 | -1.444E-04 | 2.944E-05 | -3.041E-06 | 1.388E-07 | -2.13E-09 |
| 13 | 13.0766 | -1.481E-06 | 1.278E-05 | -8.522E-07 | 2.512E-08 | -3.796E-10 | 0 | 0 |
| 14 | 0.18726 | 2.508E-03 | -2.495E-04 | 1.944E-05 | -7.235E-07 | 1.322E-08 | -8.994E-11 | 0 |
| 15 | 0.18726 | 2.508E-03 | -2.495E-04 | 1.944E-05 | -7.235E-07 | 1.322E-08 | -8.994E-11 | 0 |
| 16 | 90 | -5.768E-05 | 1.525E-05 | 3.581E-07 | 3.538E-08 | -1.411E-09 | 7.546E-12 | 0 |
| 17 | -5.30327 | -1.502E-03 | -4.002E-05 | 1.138E-06 | 8.153E-08 | -9.791E-10 | -5.542E-11 | 4.498E-13 |
| 18 | -5.71414 | -1.542E-03 | -4.468E-05 | 3.12E-06 | -1.729E-08 | -1.958E-09 | 6.936E-11 | -1.23E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.86 | mm | 0.0234 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.99 | mm | 0.0799 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -42.28 | mm | 0.338 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 129.31 | mm | 1.03 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.9 | mm | 0.0952 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 17.54 | mm | 0.14 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.71 | mm | 0.0777 | printed | TABLE-US-00024 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -8.42 | mm | 0.0674 | printed | TABLE-US-00024 or the text next to it |
| f_element9 | focal length of element 9 in air |  | 65.3 | mm | 0.522 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
