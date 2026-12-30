# Wide-angle lens, 7 elements, 1.902 mm, f/1.9

- lens: US12461342B2/table-9
- source: US12461342B2
- example: Table 9, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.902
- f_number: 1.9
- half_field_deg: 95
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system with
wide field of view". It has 7 elements and 12 aspheric surfaces. The focal length is 1.902 mm at
f/1.9, with a half field of 95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.551 | 0.8 | 1.776 / 49.6 | element 1 |
| 2 | 3.596 | 2.52 | air |  |
| 3 | -8.744 | 0.8 | 1.539 / 56 | element 2, asphere |
| 4 | 4.652 | 1.189 | air | asphere |
| 5 | -13.895 | 1.21 | 1.613 / 26.9 | element 3, asphere |
| 6 | -3.759 | 0.846 | air | asphere |
| 7 | -4.566 | 1.551 | 1.621 / 63.9 | element 4, asphere |
| 8 | -3.026 | 0.11 | air | asphere |
| 9 | infinity | 0.194 | air | stop |
| 10 | 3.879 | 1.875 | 1.539 / 56 | element 5, asphere |
| 11 | -3.155 | 0.11 | air | asphere |
| 12 | -3.487 | 0.8 | 1.646 / 23.5 | element 6, asphere |
| 13 | 3.54 | 0.351 | air | asphere |
| 14 | 4.627 | 2.138 | 1.539 / 56 | element 7, asphere |
| 15 | -4.643 | 0.6 | air | asphere |
| 16 | infinity | 0.4 | 1.519 / 64.2 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.4 | 1.5 / 67 |  |
| 19 | infinity | 0.605 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.6607E-02 | -2.656E-03 | 1.8046E-04 | -4.5935E-06 |
| 4 | 0 | 2.2258E-02 | -2.2668E-04 | -3.1969E-04 | 0 |
| 5 | 0 | -3.187E-03 | 2.9622E-03 | -4.7754E-04 | 0 |
| 6 | 0 | 1.0008E-02 | 1.3047E-03 | -4.1102E-04 | 4.3019E-05 |
| 7 | 0 | 1.0492E-02 | -3.9427E-03 | 6.6218E-05 | 6.7837E-06 |
| 8 | 0 | -5.9628E-04 | -2.1663E-04 | 3.4241E-05 | 0 |
| 10 | 0 | -5.8152E-03 | 4.8984E-04 | 3.0715E-04 | -4.8946E-05 |
| 11 | 0 | -8.7467E-03 | 1.0508E-02 | -2.7726E-03 | 2.0467E-04 |
| 12 | 0 | -9.3447E-03 | 1.0221E-02 | -2.9155E-03 | 1.2953E-04 |
| 13 | 0 | -5.4431E-03 | 2.0035E-03 | -3.8528E-04 | 1.2886E-05 |
| 14 | -1.3809 | -5.3928E-03 | 1.4448E-03 | -2.373E-04 | 1.0567E-05 |
| 15 | -3.5799 | 1.1199E-03 | 3.5597E-04 | -1.1135E-04 | -1.315E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.902 | mm | 0.00761 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.759 | mm | 0.0541 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.518 | mm | 0.0441 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.041 | mm | 0.0643 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.425 | mm | 0.0834 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.56 | mm | 0.0285 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.603 | mm | 0.0208 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 4.677 | mm | 0.0374 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 2.505 | mm | 0.01 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- Index: the patent does not say for which light it is. 4 of the 7 materials are known glasses and
  plastics that have this index at the e line (546.1 nm), none at the d line: 1.519 is the glass
  with 1.51680 at the d line.
