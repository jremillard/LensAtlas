# Miniature camera lens, 4 elements, 1.98 mm, f/2.1

- lens: US9329361B1/embodiment-2
- source: US9329361B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.98
- f_number: 2.1
- half_field_deg: 41.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Glory Science Co., Ltd. from the patent "Optical imaging lens assembly".
It has 4 elements and 8 aspheric surfaces. The focal length is 1.98 mm at f/2.1, with a half field
of 41.8 degrees.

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
- Half field: 41.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.045 | air | stop |
| 2 | 1.675 | 0.509 | 1.544 / 55.9 | element 1, asphere |
| 3 | -3.167 | 0.251 | air | asphere |
| 4 | -1.347 | 0.22 | 1.641 / 22.6 | element 2, asphere |
| 5 | -4.042 | 0.058 | air | asphere |
| 6 | -2.249 | 0.568 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.596 | 0.037 | air | asphere |
| 8 | 1.085 | 0.311 | 1.535 / 56.3 | element 4, asphere |
| 9 | 0.471 | 0.336 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.49 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 9.0425 | -3.8038E-01 | -1.3446E+00 | 1.3553E+01 | -1.5488E+02 | 6.8126E+02 | -1.2385E+03 |
| 3 | 5.8101 | -4.8451E-01 | 1.2673E-01 | -1.2872E+00 | 7.1141E-01 | 5.15E+00 | -9.9423E+00 |
| 4 | 2.5337 | -1.011E+00 | 2.292E+00 | -4.953E-01 | 5.24E+00 | -1.6681E+01 | 1.8969E+01 |
| 5 | 7.9106 | -3.8246E-01 | 7.3739E-01 | -7.1824E-02 | 7.4569E-02 | -9.9133E-01 | 1.0546E+00 |
| 6 | 5.6523 | 7.7067E-01 | -1.7237E+00 | 1.6371E+00 | 1.0412E+00 | -3.1193E+00 | 2.4544E+00 |
| 7 | -4.1066 | -3.9717E-01 | 8.4106E-01 | -1.1519E+00 | 2.0018E-01 | 1.2201E+00 | -5.8144E-01 |
| 8 | -0.88061 | -7.3201E-01 | 3.3784E-01 | 3.6457E-02 | -4.4849E-01 | 5.4749E-01 | -2.2109E-01 |
| 9 | -3.7748 | -2.7248E-01 | 1.6867E-01 | -8.9784E-02 | 2.8915E-02 | -2.7625E-03 | -9.429E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.98 | mm | 0.00792 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.09 | mm | 0.0167 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.25 | mm | 0.026 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.33 | mm | 0.0106 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.86 | mm | 0.0149 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated -1.88923): printed -1.86, the single element of the
  table gives -1.889.
