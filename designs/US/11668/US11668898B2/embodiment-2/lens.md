# Miniature camera lens, 5 elements, 3.05 mm, f/2.45

- lens: US11668898B2/embodiment-2
- source: US11668898B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.05
- f_number: 2.45
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 3.05 mm at f/2.45, with a half field of 42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.233 | air | stop |
| 2 | 0.941 | 0.39 | 1.534 / 55.9 | element 1, asphere |
| 3 | 2.48 | 0.165 | air | asphere |
| 4 | -24.919 | 0.2 | 1.658 / 17.1 | element 2, asphere |
| 5 | -18.267 | 0.088 | air | asphere |
| 6 | infinity | 0.137 | air |  |
| 7 | -2.85 | 0.381 | 1.705 / 14 | element 3, asphere |
| 8 | -10.335 | 0.23 | air | asphere |
| 9 | 5.436 | 0.572 | 1.529 / 45.4 | element 4, asphere |
| 10 | -3.768 | 0.6 | air | asphere |
| 11 | -5.194 | 0.29 | 1.566 / 37.4 | element 5, asphere |
| 12 | 2.439 | 0.25 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.131 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -9.5374 | 1.4217E+00 | -4.8449E+00 | 1.826E+01 | -4.6281E+01 | 6.9354E+01 | -4.4435E+01 | 0 |
| 3 | 0 | -2.2431E-02 | 5.4115E-01 | -7.0169E+00 | 4.7037E+01 | -1.8082E+02 | 3.661E+02 | -3.0793E+02 |
| 4 | 0 | -1.6207E-01 | 1.2996E+00 | -1.3617E+01 | 9.6477E+01 | -3.6613E+02 | 7.2313E+02 | -5.8895E+02 |
| 5 | 0 | 8.8657E-02 | -3.7061E+00 | 6.67E+01 | -6.2573E+02 | 3.717E+03 | -1.3858E+04 | 3.1629E+04 |
| 7 | 0 | -3.4231E-01 | -6.6258E-01 | 1.7412E+01 | -1.5387E+02 | 7.941E+02 | -2.4889E+03 | 4.6494E+03 |
| 8 | 0 | -5.1605E-01 | 1.5985E+00 | -5.0478E+00 | 1.3313E+01 | -2.3683E+01 | 2.8671E+01 | -2.3803E+01 |
| 9 | 0 | -5.8712E-01 | 1.2143E+00 | -3.1194E+00 | 5.7391E+00 | -6.2709E+00 | 4.0303E+00 | -1.4766E+00 |
| 10 | 3.0924 | -2.145E-01 | 2.0835E-01 | -1.7632E-01 | -1.4535E-01 | 6.3794E-01 | -6.9399E-01 | 3.5921E-01 |
| 11 | 0 | -4.4066E-01 | 1.5663E-01 | 2.0867E-01 | -2.37E-01 | 1.1214E-01 | -2.983E-02 | 4.6304E-03 |
| 12 | -1.1451 | -2.6681E-01 | 9.3996E-02 | 1.5227E-02 | -2.9581E-02 | 1.3392E-02 | -3.2899E-03 | 4.733E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | -4.0404E+04 | 2.2304E+04 |
| 7 | -4.7711E+03 | 2.0869E+03 |
| 8 | 1.2279E+01 | -2.8984E+00 |
| 9 | 2.7597E-01 | -1.9189E-02 |
| 10 | -9.1849E-02 | 9.3385E-03 |
| 11 | -3.9243E-04 | 1.4065E-05 |
| 12 | -3.7319E-05 | 1.2382E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.05 | mm | 0.0122 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.61 | mm | 0.0209 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 102.78 | mm | 0.822 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.7 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.89 | mm | 0.0231 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
