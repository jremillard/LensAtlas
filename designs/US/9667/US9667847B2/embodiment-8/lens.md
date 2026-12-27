# Miniature camera lens, 4 elements, 3.9 mm, f/2.3

- lens: US9667847B2/embodiment-8
- source: US9667847B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: 2.3
- half_field_deg: 17.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging device and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 3.9 mm at f/2.3, with a half field of 17.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.271 | 0.963 | 1.535 / 55.7 | element 1, asphere |
| 2 | -3.217 | -0.058 | air | asphere |
| 3 | infinity | 0.108 | air | stop |
| 4 | -4.805 | 0.575 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.373 | 0.562 | air | asphere |
| 6 | -3.335 | 0.45 | 1.639 / 23.5 | element 3, asphere |
| 7 | -1.707 | 0.144 | air | asphere |
| 8 | -1.531 | 0.28 | 1.544 / 55.9 | element 4, asphere |
| 9 | -24.253 | 0.3 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.443 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -3.6477 | 2.1476E-01 | -3.8252E-01 | 1.1206E+00 | -2.2628E+00 | 2.2325E+00 | -8.8159E-01 |
| 2 | 8.9737 | -1.4846E-01 | 1.2366E+00 | -4.6978E+00 | 1.0277E+01 | -1.1457E+01 | 4.9083E+00 |
| 4 | 18.741 | -1.5241E-01 | 2.395E+00 | -1.218E+01 | 3.6202E+01 | -5.4468E+01 | 3.2021E+01 |
| 5 | 1.297 | 1.6074E-01 | -2.7328E-01 | 6.2536E+00 | -3.2013E+01 | 8.5172E+01 | -8.2056E+01 |
| 6 | 1.0024 | -2.1697E-01 | -7.2383E-01 | 1.7359E+00 | -2.292E+00 | -2.879E+00 | 8.1971E+00 |
| 7 | -4.7011 | 7.6612E-02 | -1.4738E+00 | 3.9842E+00 | -6.0518E+00 | 4.5244E+00 | -1.0852E+00 |
| 8 | 0.29984 | 4.4889E-01 | -2.0383E+00 | 5.6654E+00 | -8.5144E+00 | 6.7475E+00 | -2.1461E+00 |
| 9 | 2.0539 | -3.9183E-02 | -3.6964E-01 | 8.6227E-01 | -1.0082E+00 | 5.8735E-01 | -1.3194E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.84 | mm | 0.0147 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.41 | mm | 0.0193 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.94 | mm | 0.0395 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.02 | mm | 0.0242 | printed | TABLE-US-00021 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.64 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.436825). The patent means something else, or the number was misread.
