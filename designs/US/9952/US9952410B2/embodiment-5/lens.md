# Wide-angle lens, 6 elements, 1 mm, f/2

- lens: US9952410B2/embodiment-5
- source: US9952410B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 88
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1 mm at f/2, with a half field of 88 degrees.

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
- Half field: 88.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.413 | 0.49 | 1.535 / 55.8 | element 1, asphere |
| 2 | 1.864 | 2.604 | air | asphere |
| 3 | -1.74 | 1.042 | 1.583 / 30.2 | element 2, asphere |
| 4 | -1.642 | 0.858 | air | asphere |
| 5 | infinity | 0.05 | air | stop |
| 6 | -35.714 | 0.481 | 1.535 / 55.8 | element 3, asphere |
| 7 | -1.748 | 0.273 | air | asphere |
| 8 | 3.811 | 0.947 | 1.535 / 55.8 | element 4, asphere |
| 9 | -0.782 | 0.112 | air | asphere |
| 10 | -0.596 | 0.3 | 1.639 / 23.5 | element 5, asphere |
| 11 | 16.99 | 0.092 | air | asphere |
| 12 | -5.835 | 0.785 | 1.544 / 56 | element 6, asphere |
| 13 | -0.885 | 0.193 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.565 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 6.226 | -8.3511E-05 | 1.0643E-05 | 0 | 0 | 0 | 0 |
| 2 | -0.57715 | -5.9453E-03 | 3.6327E-03 | 0 | 0 | 0 | 0 |
| 3 | -0.59869 | 3.5021E-02 | 1.6574E-03 | -8.8199E-04 | -1.063E-04 | 0 | 0 |
| 4 | -1.4318 | 8.2056E-02 | -3.7714E-02 | 2.4386E-02 | -7.802E-03 | 0 | 0 |
| 6 | -90 | 1.7484E-01 | -7.1407E-01 | 1.9098E+00 | -4.6321E+00 | 3.1105E+00 | -1.5688E-17 |
| 7 | -5.9625 | 5.6856E-02 | -8.3596E-01 | 1.4529E+00 | -2.5139E+00 | 1.7176E+00 | -1.582E-17 |
| 8 | -2.9203 | 1.2843E-01 | -6.3376E-01 | 4.7883E-01 | -5.3467E-01 | -2.2077E-16 | 0 |
| 9 | -2.5072 | 3.2226E-01 | -8.1088E-01 | -8.3244E-02 | 8.6554E-01 | -4.9276E-01 | -1.6207E-17 |
| 10 | -1.5352 | 4.2821E-01 | -6.2892E-01 | 2.7348E-01 | 4.737E-03 | 0 | 0 |
| 11 | -90 | -2.0255E-01 | 6.0369E-01 | -5.2127E-01 | 1.7622E-01 | -1.9459E-02 | 0 |
| 12 | 20 | 1.5808E-01 | 8.1276E-02 | -1.0155E-01 | 4.0548E-02 | -5.3096E-03 | -1.1216E-04 |
| 13 | -1.0103 | 3.8677E-01 | 9.0747E-02 | -2.5841E-01 | 1.7929E-01 | -5.6933E-02 | 6.1534E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.82 | mm | 0.0306 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 10.16 | mm | 0.0813 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.42 | mm | 0.0274 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.31 | mm | 0.0105 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -0.9 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 1.82 | mm | 0.0146 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
