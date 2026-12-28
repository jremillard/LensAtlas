# Miniature camera lens, 6 elements, 3.94 mm, f/2.1

- lens: US9557532B2/embodiment-2
- source: US9557532B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.94
- f_number: 2.1
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.94 mm at f/2.1, with a half field of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.328 | air | stop |
| 2 | 1.474 | 0.564 | 1.535 / 55.7 | element 1, asphere |
| 3 | 30.585 | 0.082 | air | asphere |
| 4 | -47.619 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | 4.363 | 0.324 | air | asphere |
| 6 | -6.628 | 0.283 | 1.544 / 55.9 | element 3, asphere |
| 7 | -34.508 | 0.072 | air | asphere |
| 8 | 2.844 | 0.274 | 1.544 / 55.9 | element 4, asphere |
| 9 | 11.292 | 0.388 | air | asphere |
| 10 | -1.358 | 0.273 | 1.64 / 23.3 | element 5, asphere |
| 11 | -1.576 | 0.183 | air | asphere |
| 12 | 1.943 | 0.8 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.364 | 0.6 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.11174 | 2.3343E-03 | 1.5832E-02 | -8.4995E-03 | -3.9716E-02 | 8.5618E-02 | -6.0384E-02 | 0 |
| 3 | -90 | -5.2591E-02 | 8.9665E-02 | -8.0261E-02 | 4.6299E-03 | 3.6797E-02 | -3.3085E-02 | 0 |
| 4 | -90 | -5.6655E-02 | 1.0678E-01 | 1.9565E-02 | -9.9791E-02 | 3.9348E-02 | 1.5085E-02 | 0 |
| 5 | 2.4408 | -5.6231E-03 | 1.7869E-02 | 1.6787E-01 | -2.1187E-01 | 1.6146E-01 | -1.4103E-02 | 0 |
| 6 | 1 | -7.9029E-02 | -8.1582E-02 | 5.9892E-03 | 7.8534E-02 | 9.4139E-03 | 0 | 0 |
| 7 | 1 | -1.8176E-01 | -2.0343E-02 | 2.0276E-02 | -1.0907E-02 | 5.664E-03 | 0 | 0 |
| 8 | -19.808 | -6.8228E-02 | -1.4521E-02 | -4.4084E-02 | -5.0412E-02 | 2.4422E-02 | 6.8879E-02 | -6.7805E-02 |
| 9 | 20 | 1.5838E-03 | -5.217E-02 | 5.1846E-04 | 1.2389E-02 | -7.0685E-03 | 2.0672E-03 | 0 |
| 10 | -9.8704 | -5.8078E-02 | -3.2395E-02 | 9.8373E-02 | -4.5656E-02 | 5.4894E-03 | 1.8649E-03 | -1.9111E-03 |
| 11 | -0.48227 | 8.1628E-02 | -4.2407E-02 | 3.3761E-02 | 9.8164E-03 | -5.4144E-03 | -4.0957E-03 | 1.4265E-03 |
| 12 | -20.081 | -1.7284E-01 | 9.4319E-02 | -6.5496E-02 | 3.8568E-02 | -1.2241E-02 | 1.9015E-03 | -1.1537E-04 |
| 13 | -6.8425 | -7.5084E-02 | 3.1007E-02 | -1.4033E-02 | 4.4694E-03 | -9.0502E-04 | 1.0231E-04 | -4.8045E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.94 | mm | 0.0158 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.88 | mm | 0.023 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.14 | mm | 0.0491 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -15.13 | mm | 0.121 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.91 | mm | 0.0553 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -29.83 | mm | 0.239 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -16.45 | mm | 0.132 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
