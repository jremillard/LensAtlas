# Wide-angle lens, 6 elements, 1.81 mm, f/2.15

- lens: US10215965B2/embodiment-6
- source: US10215965B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.81
- f_number: 2.15
- half_field_deg: 78
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.81 mm at f/2.15, with a half field of 78 degrees.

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
- Half field: 78.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.952 | 0.35 | 1.544 / 56 | element 1, asphere |
| 2 | 3.229 | 3.287 | air | asphere |
| 3 | -3.038 | 1.5 | 1.634 / 23.8 | element 2, asphere |
| 4 | -4.134 | 1.896 | air | asphere |
| 5 | infinity | 0.05 | air | stop |
| 6 | 4.299 | 0.605 | 1.544 / 56 | element 3, asphere |
| 7 | -3.618 | 1.373 | air | asphere |
| 8 | 392.901 | 0.993 | 1.544 / 56 | element 4, asphere |
| 9 | -1.644 | 0.186 | air | asphere |
| 10 | -1.286 | 0.837 | 1.66 / 20.4 | element 5, asphere |
| 11 | 12.751 | 0.133 | air | asphere |
| 12 | -4.413 | 0.858 | 1.544 / 56 | element 6, asphere |
| 13 | -1.131 | 0.5 | air | asphere |
| 14 | infinity | 0.54 | 1.517 / 64.2 |  |
| 15 | infinity | 0.746 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -10.594 | -4.1404E-05 | 2.1123E-07 | 0 | 0 | 0 | 0 | 0 |
| 2 | -0.81776 | -2.2098E-03 | 4.5122E-04 | 0 | 0 | 0 | 0 | 0 |
| 3 | -0.63813 | 6.4747E-03 | 4.7706E-05 | -2.7063E-05 | 8.4284E-07 | 0 | 0 | 0 |
| 4 | -0.93035 | 1.2888E-02 | -1.2155E-03 | 5.4045E-04 | -6.1461E-05 | 0 | 0 | 0 |
| 6 | -2.2893 | 2.1193E-02 | -1.3945E-02 | 2.6686E-02 | -1.645E-02 | 4.8398E-03 | 5.913E-15 | 0 |
| 7 | -1.4234 | 1.8223E-02 | -4.3437E-03 | 1.0781E-02 | -5.4073E-03 | 2.6725E-03 | 5.0034E-15 | 0 |
| 8 | -90 | 2.1335E-02 | -1.8008E-02 | 5.3825E-03 | -1.7687E-03 | 1.4429E-13 | 0 | 0 |
| 9 | -5.3763 | 1.4672E-02 | -4.2477E-02 | -2.0684E-03 | 5.506E-03 | -7.6672E-04 | 8.2069E-16 | 0 |
| 10 | -1.1887 | 5.362E-02 | -4.3161E-02 | 5.2814E-03 | 1.6683E-03 | 0 | 0 | 0 |
| 11 | -90 | -5.1033E-02 | 2.467E-02 | -7.8981E-03 | 1.0986E-03 | -3.0278E-05 | 0 | 0 |
| 12 | -8.5141 | 3.3879E-02 | 1.3532E-03 | -1.5754E-03 | 2.219E-04 | -8.2616E-06 | -5.3866E-08 | 0 |
| 13 | -0.93066 | 9.4745E-02 | 1.7641E-02 | -7.0295E-03 | 1.0101E-03 | -8.8587E-05 | 2.9551E-06 | 1.9601E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.81 | mm | 0.00724 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.58 | mm | 0.0526 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -38.5 | mm | 0.308 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.71 | mm | 0.0297 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.01 | mm | 0.0241 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.73 | mm | 0.0138 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.56 | mm | 0.0205 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
