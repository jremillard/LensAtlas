# Camera lens, 5 elements, 10.91 mm, f/2.65

- lens: US10802251B2/embodiment-6
- source: US10802251B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.91
- f_number: 2.65
- half_field_deg: 14.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens assembly,
image capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 10.91 mm at f/2.65, with a half field of 14.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.688 | air | stop |
| 2 | 3.073 | 1.271 | 1.534 / 55.9 | element 1, asphere |
| 3 | -6.61 | 0.145 | air | asphere |
| 4 | -3.24 | 1.716 | 1.584 / 28.2 | element 2, asphere |
| 5 | 5.574 | 0.058 | air | asphere |
| 6 | 2.123 | 0.687 | 1.671 / 19.5 | element 3, asphere |
| 7 | 2.091 | 0.362 | air | asphere |
| 8 | 9.086 | 0.452 | 1.584 / 28.2 | element 4, asphere |
| 9 | 84.896 | 0.583 | air | asphere |
| 10 | 3.135 | 0.287 | 1.671 / 19.5 | element 5, asphere |
| 11 | 3.178 | 1.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 3.681 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.69401 | -3.5228E-03 | -2.4492E-03 | 1.5842E-03 | -7.7019E-04 | 1.6613E-04 | -1.6269E-05 | 0 |
| 3 | -14.541 | 1.9596E-02 | -7.515E-03 | 4.0347E-03 | -1.7559E-03 | 3.3109E-04 | -2.1976E-05 | 0 |
| 4 | -1.6068 | 5.7076E-02 | -2.3224E-02 | 9.125E-03 | -2.7178E-03 | 4.2832E-04 | -2.4358E-05 | 0 |
| 5 | -36.472 | 7.1259E-02 | -4.7029E-02 | 1.8229E-02 | -1.8488E-03 | -9.2657E-04 | 1.7405E-04 | 0 |
| 6 | -4.3784 | 1.51E-02 | -2.4599E-02 | 7.1604E-03 | 1.8421E-03 | -1.4839E-03 | 1.866E-04 | 0 |
| 7 | -1.6103 | -8.3161E-02 | 4.2412E-02 | -1.6372E-02 | 2.2954E-03 | -3.8524E-04 | 1.1311E-04 | 0 |
| 8 | 22.413 | -7.2983E-02 | 8.3743E-02 | -3.7259E-02 | 6.9739E-03 | -3.99E-03 | 1.676E-03 | -2.0285E-04 |
| 9 | -29.094 | -4.6192E-02 | 7.8081E-02 | -2.1494E-02 | -1.1373E-02 | 7.7661E-03 | -1.6357E-03 | 1.2262E-04 |
| 10 | -6.9576 | -6.2879E-02 | 5.8846E-02 | -3.8665E-02 | 1.6441E-02 | -4.1971E-03 | 5.7467E-04 | -3.2686E-05 |
| 11 | -9.9464 | -4.0647E-02 | 3.3515E-02 | -2.3303E-02 | 1.0395E-02 | -2.7002E-03 | 3.6727E-04 | -2.0432E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.91 | mm | 0.0436 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.12 | mm | 0.033 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.27 | mm | 0.0262 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 27.21 | mm | 0.218 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 17.38 | mm | 0.139 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 93.9 | mm | 0.751 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
