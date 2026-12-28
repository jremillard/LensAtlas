# Miniature camera lens, 5 elements, 5.65 mm, f/1.95

- lens: US9488807B2/embodiment-5
- source: US9488807B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.65
- f_number: 1.95
- half_field_deg: 29.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.65 mm at f/1.95, with a half field of 29.1 degrees.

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
- Half field: 29.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.48 | air | stop |
| 2 | 2.311 | 1.685 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.773 | 0.05 | air | asphere |
| 4 | 2.006 | 0.363 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.977 | 0.803 | air | asphere |
| 6 | -21.162 | 1.214 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.651 | 0.05 | air | asphere |
| 8 | 67.4 | 0.957 | 1.639 / 23.5 | element 4, asphere |
| 9 | -3.57 | 0.33 | air | asphere |
| 10 | -1.711 | 0.55 | 1.53 / 55.8 | element 5, asphere |
| 11 | 4.985 | 0.2 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.607 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.9403 | 1.7482E-02 | 7.7984E-03 | -1.7762E-02 | 2.0927E-02 | -1.3221E-02 | 4.2837E-03 | -5.6737E-04 |
| 3 | -13.221 | -6.1176E-01 | 1.2415E+00 | -1.5216E+00 | 1.1461E+00 | -5.1905E-01 | 1.2887E-01 | -1.3436E-02 |
| 4 | -19.419 | -4.5492E-01 | 7.9956E-01 | -7.7788E-01 | 3.8269E-01 | -5.9857E-02 | -1.9622E-02 | 6.507E-03 |
| 5 | -9.7088 | -3.085E-02 | -1.718E-02 | 2.8611E-01 | -4.9527E-01 | 3.9416E-01 | -1.5435E-01 | 2.413E-02 |
| 6 | 1.639 | -2.9968E-02 | -1.3553E-02 | 4.2687E-02 | -3.0015E-02 | 1.1503E-02 | -3.0164E-03 | 3.4319E-04 |
| 7 | -76.328 | -4.7885E-01 | 5.5198E-01 | -3.8352E-01 | 1.7731E-01 | -5.0174E-02 | 7.6078E-03 | -4.705E-04 |
| 8 | 90 | -2.6929E-01 | 2.3373E-01 | -1.0399E-01 | 2.7983E-02 | -4.4803E-03 | 3.6823E-04 | -1.1946E-05 |
| 9 | -0.16702 | 9.8316E-02 | -1.7401E-01 | 1.2351E-01 | -4.3484E-02 | 8.2056E-03 | -7.9392E-04 | 3.0664E-05 |
| 10 | -8.5851 | -6.1832E-02 | -1.8385E-02 | 4.3053E-02 | -1.8873E-02 | 3.7664E-03 | -3.6035E-04 | 1.3257E-05 |
| 11 | 1.6033 | -1.0269E-01 | 6.2634E-02 | -2.2232E-02 | 4.6774E-03 | -5.8736E-04 | 4.0579E-05 | -1.1851E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.65 | mm | 0.0226 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.79 | mm | 0.0623 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 55.35 | mm | 0.443 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.91 | mm | 0.0633 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.33 | mm | 0.0426 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.34 | mm | 0.0187 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
