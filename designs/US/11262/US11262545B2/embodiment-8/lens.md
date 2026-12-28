# Camera lens, 6 elements, 12.15 mm, f/3.1

- lens: US11262545B2/embodiment-8
- source: US11262545B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.15
- f_number: 3.1
- half_field_deg: 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image capturing
unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length is 12.15
mm at f/3.1, with a half field of 12.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.596 | air |  |
| 2 | 3.76 | 2.1 | 1.544 / 56 | element 1, asphere |
| 3 | 48.848 | 0.048 | air | asphere |
| 4 | 7.956 | 0.369 | 1.583 / 30.2 | element 2, asphere |
| 5 | 2.424 | 0.108 | air | asphere |
| 6 | 4.016 | 0.614 | 1.544 / 56 | element 3, asphere |
| 7 | -15.21 | 0.013 | air | asphere |
| 8 | infinity | 0.082 | air | stop |
| 9 | 26.794 | 1.322 | 1.583 / 30.2 | element 4, asphere |
| 10 | 2.581 | 0.262 | air | asphere |
| 11 | 19.485 | 0.992 | 1.679 / 18.4 | element 5, asphere |
| 12 | -32.755 | 0.088 | air | asphere |
| 13 | 3.029 | 0.483 | 1.614 / 26 | element 6, asphere |
| 14 | 3.526 | 0.64 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 4.885 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.67045 | -2.0116E-03 | -2.6437E-04 | 1.7736E-06 | 6.112E-07 | -4.3992E-07 | 0 | 0 |
| 3 | -46.794 | 4.8645E-03 | -2.8038E-03 | 1.4225E-03 | -4.2238E-04 | 4.5741E-05 | 0 | 0 |
| 4 | 16.203 | -3.7739E-02 | 1.8587E-02 | -7.8671E-03 | 1.6082E-03 | -1.6515E-04 | 0 | 0 |
| 5 | 0.68345 | -6.308E-02 | 2.7788E-02 | -1.4023E-02 | 2.9802E-03 | -3.8785E-04 | 0 | 0 |
| 6 | 0 | 4.5174E-03 | -2.5431E-03 | -8.5223E-05 | -5.281E-05 | -3.3864E-05 | 0 | 0 |
| 7 | 0 | 8.418E-04 | -2.2821E-03 | -2.3898E-04 | 1.9337E-04 | -2.6851E-05 | 0 | 0 |
| 9 | -1 | -3.2464E-02 | 9.6011E-03 | -1.2627E-03 | -4.0352E-04 | 1.3091E-04 | 0 | 0 |
| 10 | -2.7997 | 1.203E-02 | -1.7327E-02 | 1.8368E-02 | -7.0646E-03 | 1.0913E-03 | 0 | 0 |
| 11 | 90 | 7.1369E-02 | -5.4481E-02 | 3.6285E-02 | -1.3872E-02 | 2.4425E-03 | -1.3971E-04 | 0 |
| 12 | -1 | 4.906E-02 | -5.7686E-02 | 5.9017E-02 | -2.7621E-02 | 5.5049E-03 | -3.3622E-04 | 0 |
| 13 | -13.874 | -1.2494E-02 | -6.7359E-02 | 6.852E-02 | -3.0146E-02 | 5.2959E-03 | -1.187E-04 | -2.5616E-05 |
| 14 | -19.692 | -3.286E-02 | -1.6663E-02 | 1.4395E-02 | -2.912E-03 | -1.7909E-03 | 9.4766E-04 | -1.2836E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.15 | mm | 0.0486 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.37 | mm | 0.059 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.14 | mm | 0.0491 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.91 | mm | 0.0473 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 18.13 | mm | 0.145 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 25.59 | mm | 0.205 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
