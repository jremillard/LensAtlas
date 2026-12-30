# Wide-angle lens, 6 elements, 2.946 mm, f/2.57

- lens: US12782681B2/example-4
- source: US12782681B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.946
- f_number: 2.57
- half_field_deg: 52.75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus,
and lens apparatus". It has 6 elements and 12 aspheric surfaces. The focal length is 2.946 mm at
f/2.57, with a half field of 52.75 degrees.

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
- Half field: 52.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.658 | 0.5 | 1.53504 / 55.7 | element 1, asphere |
| 2 | -30.836 | 0.7 | air | asphere |
| 3 | infinity | 0.13 | air | stop |
| 4 | -9.207 | 0.69 | 1.53504 / 55.7 | element 2, asphere |
| 5 | -1.993 | 0.36 | air | asphere |
| 6 | 7.4 | 1.25 | 1.53504 / 55.7 | element 3, asphere |
| 7 | -2.336 | 0.29 | air | asphere |
| 8 | -0.914 | 0.4 | 1.6707 / 19.3 | element 4, asphere |
| 9 | -1.482 | 0.1 | air | asphere |
| 10 | 5.701 | 0.78 | 1.53504 / 55.7 | element 5, asphere |
| 11 | -5.993 | 0.08 | air | asphere |
| 12 | 2.111 | 0.6 | 1.6707 / 19.3 | element 6, asphere |
| 13 | 1.244 | 0.72 | air | asphere |
| 14 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -10 | 5.61175E-02 | -1.5038E-02 | 2.88552E-03 | -3.03416E-04 | 1.31367E-05 |
| 2 | 7.71923 | 1.05704E-01 | -3.69317E-03 | 6.4934E-04 | -2.28333E-03 | 3.05181E-03 |
| 4 | 0 | -7.33122E-02 | -3.56565E-02 | -1.21429E-02 | -5.18042E-02 | 0 |
| 5 | 0 | -6.55551E-02 | -2.51965E-02 | 1.67314E-02 | -2.80733E-02 | 0 |
| 6 | 0 | -2.13289E-02 | 6.16056E-03 | -1.7139E-03 | -9.21731E-04 | 0 |
| 7 | 0 | -2.23579E-02 | -4.14788E-03 | 5.77057E-03 | -1.59222E-03 | 0 |
| 8 | -1.82227 | -2.59014E-02 | 3.24122E-02 | -7.67586E-03 | 8.03138E-04 | 0 |
| 9 | -0.548902 | 7.92887E-02 | -7.05805E-03 | 3.42842E-03 | -2.61252E-04 | 0 |
| 10 | 3.72147 | 2.82999E-02 | -1.44233E-02 | 1.08416E-03 | -7.23917E-06 | 0 |
| 11 | -7.25742 | 1.19414E-01 | -4.25677E-02 | 6.8646E-03 | -6.17852E-04 | 2.34147E-05 |
| 12 | -0.837208 | -6.6871E-02 | 2.03052E-03 | 8.55185E-04 | -1.24435E-04 | 4.782E-06 |
| 13 | -3.30201 | -3.43016E-02 | 4.2815E-03 | -2.61852E-04 | 7.9805E-06 | -1.68955E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.946 | mm | 0.0118 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.807 | mm | 0.0625 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.6 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.475 | mm | 0.0278 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.956 | mm | 0.0396 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.591 | mm | 0.0447 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.45 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 52.75 deg | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, aspheric
  terms.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- **Corrected misprint:** the aspheric term A6 of surface 13 is 4.2815E-03, not -4.2815E-03; the
  sign is wrong in the patent. Traced with TrueRay, the light spots from the middle to the edge of
  the field are now 0.58, 2.1, 3.1, 19 micrometers (rms radius); with the printed value they are
  0.61, 23, 59, no light. No other single wrong digit, sign or power of ten in the table does as
  well, and the printed focal lengths don't depend on this value. The text prints "A6 -4.28150e-03"
  without the equals sign that all other terms have, so the minus is most likely that sign, misread.
  In the other examples of this kind A6 of this surface is positive, too.
