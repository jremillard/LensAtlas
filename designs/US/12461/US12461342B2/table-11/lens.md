# Wide-angle lens, 7 elements, 1.902 mm, f/1.859

- lens: US12461342B2/table-11
- source: US12461342B2
- example: Table 11, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.902
- f_number: 1.859
- half_field_deg: 95
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system with
wide field of view". It has 7 elements and 12 aspheric surfaces. The focal length is 1.902 mm at
f/1.86, with a half field of 95 degrees.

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
| 1 | 14.843 | 0.8 | 1.776 / 49.6 | element 1 |
| 2 | 3.547 | 2.267 | air |  |
| 3 | -14.486 | 0.8 | 1.539 / 56 | element 2, asphere |
| 4 | 4.45 | 1.311 | air | asphere |
| 5 | -9.634 | 1.214 | 1.613 / 26.9 | element 3, asphere |
| 6 | -3.379 | 0.98 | air | asphere |
| 7 | -4.037 | 1.341 | 1.558 / 43 | element 4, asphere |
| 8 | -3.026 | 0.11 | air | asphere |
| 9 | infinity | 0.439 | air | stop |
| 10 | 4.196 | 1.815 | 1.621 / 63.9 | element 5, asphere |
| 11 | -3.349 | 0.148 | air | asphere |
| 12 | -3.819 | 0.8 | 1.655 / 21 | element 6, asphere |
| 13 | 3.983 | 0.341 | air | asphere |
| 14 | 5.251 | 2.456 | 1.539 / 56 | element 7, asphere |
| 15 | -5.812 | 0.6 | air | asphere |
| 16 | infinity | 0.4 | 1.519 / 64.2 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.4 | 1.5 / 67 |  |
| 19 | infinity | 0.278 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.5653E-02 | -2.2529E-03 | 1.3183E-04 | -2.7992E-06 |
| 4 | 0 | 2.0861E-02 | -4.8537E-04 | -2.582E-04 | 0 |
| 5 | 0 | -3.7074E-03 | 2.452E-03 | -3.7487E-04 | 0 |
| 6 | 0 | 1.0245E-02 | 8.8298E-04 | -2.4574E-04 | 2.3174E-05 |
| 7 | 0 | 1.1974E-02 | -4.1928E-03 | -3.4026E-05 | 5.3304E-05 |
| 8 | 0 | -7.8247E-04 | -6.7484E-04 | 1.3259E-04 | 0 |
| 10 | 0 | -4.569E-03 | 6.7139E-05 | 3.9199E-04 | -6.2293E-05 |
| 11 | 0 | -6.4148E-04 | 3.4123E-03 | -6.0173E-04 | -8.7821E-06 |
| 12 | 0 | -4.447E-03 | 5.3685E-03 | -1.4911E-03 | 9.0308E-06 |
| 13 | 0 | -7.1297E-03 | 6.1769E-03 | -1.4007E-03 | 9.4811E-05 |
| 14 | -0.71251 | -1.0628E-02 | 4.2664E-03 | -6.7759E-04 | 3.4166E-05 |
| 15 | -3.3944 | 1.0232E-03 | 2.6126E-04 | -9.8906E-05 | 8.3689E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.902 | mm | 0.00761 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.198 | mm | 0.0496 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.224 | mm | 0.0498 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.907 | mm | 0.0633 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.68 | mm | 0.117 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.304 | mm | 0.0264 | printed | TABLE-US-00011 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.86 | mm | 0.0229 | printed | TABLE-US-00011 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 5.55 | mm | 0.0444 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 2.178 | mm | 0.00871 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- Index: the patent does not say for which light it is. 3 of the 8 materials are known glasses and
  plastics that have this index at the e line (546.1 nm), none at the d line: 1.519 is the glass
  with 1.51680 at the d line.
