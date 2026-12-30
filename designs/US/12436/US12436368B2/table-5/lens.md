# Wide-angle lens, 7 elements, 1.909 mm, f/1.858

- lens: US12436368B2/table-5
- source: US12436368B2
- example: Table 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.909
- f_number: 1.858
- half_field_deg: 95
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 7 elements and 12 aspheric surfaces. The focal length is 1.909 mm at f/1.86, with a half field
of 95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.484 | 0.8 | 1.776 / 49.6 | element 1 |
| 2 | 3.5 | 2.151 | air |  |
| 3 | -9.356 | 0.8 | 1.539 / 56 | element 2, asphere |
| 4 | 3.789 | 0.995 | air | asphere |
| 5 | -13.763 | 1.386 | 1.778 / 23.9 | element 3, asphere |
| 6 | -5.073 | 0.825 | air | asphere |
| 7 | infinity | 0.265 | air | stop |
| 8 | -8.489 | 1.744 | 1.539 / 56 | element 4, asphere |
| 9 | -3.049 | 0.11 | air | asphere |
| 10 | 4.42 | 1.937 | 1.537 / 56.1 | element 5, asphere |
| 11 | -3.848 | 0.18 | air | asphere |
| 12 | -4.019 | 0.8 | 1.668 / 20.4 | element 6, asphere |
| 13 | 5.278 | 0.548 | air | asphere |
| 14 | 5.006 | 2.109 | 1.539 / 56 | element 7, asphere |
| 15 | -5.528 | 0.6 | air | asphere |
| 16 | infinity | 0.4 | 1.519 / 64.2 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.4 | 1.5 / 67 |  |
| 19 | infinity | 0.451 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.678E-02 | -2.568E-03 | 1.816E-04 | -4.561E-06 |
| 4 | 0 | 2.943E-02 | -2.137E-04 | 6.929E-04 | -2.495E-04 |
| 5 | 0 | 5.113E-03 | 1.697E-03 | -2.793E-04 | -9.241E-05 |
| 6 | 0 | 1.178E-02 | 6.915E-04 | -5.354E-04 | 3.816E-05 |
| 8 | 0 | 1.609E-02 | -4.557E-03 | 3.441E-04 | -1.128E-04 |
| 9 | 0 | 8.056E-04 | 9.917E-05 | -1.505E-04 | 0 |
| 10 | 0 | -6.867E-03 | 7.591E-04 | 9.178E-06 | 5.503E-07 |
| 11 | 0 | -1.461E-02 | 9.317E-03 | -1.92E-03 | 1.299E-04 |
| 12 | 0 | -8.673E-03 | 6.743E-03 | -1.723E-03 | 9.972E-05 |
| 13 | 0 | 3.555E-03 | -1.669E-03 | 1.777E-04 | -1.017E-05 |
| 14 | -0.759 | -2.713E-03 | 3.144E-04 | -1.883E-05 | -2.17E-06 |
| 15 | -12.07 | -6.829E-03 | 1.491E-03 | -1.225E-04 | 1.677E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.909 | mm | 0.00764 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.785 | mm | 0.0543 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.899 | mm | 0.0392 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.653 | mm | 0.0772 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.936 | mm | 0.0635 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.172 | mm | 0.0334 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.302 | mm | 0.0264 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 5.241 | mm | 0.0419 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 2.351 | mm | 0.0094 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- Index: the patent does not say for which light it is. 3 of the 7 materials are known glasses and
  plastics that have this index at the e line (546.1 nm), none at the d line: 1.519 is the glass
  with 1.51680 at the d line.
