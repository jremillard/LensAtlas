# Miniature camera lens, 6 elements, 4.16 mm, f/1.6

- lens: US9435983B2/embodiment-3
- source: US9435983B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.16
- f_number: 1.6
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile device". It has 6 elements and 12 aspheric surfaces. The
focal length is 4.16 mm at f/1.6, with a half field of 36 degrees.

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
| 1 | infinity | -0.438 | air | stop |
| 2 | 1.814 | 0.814 | 1.544 / 55.9 | element 1, asphere |
| 3 | 23.091 | 0.078 | air | asphere |
| 4 | 2.92 | 0.25 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.655 | 0.388 | air | asphere |
| 6 | 5.341 | 0.525 | 1.544 / 55.9 | element 3, asphere |
| 7 | -11.392 | 0.167 | air | asphere |
| 8 | -2.097 | 0.512 | 1.639 / 23.5 | element 4, asphere |
| 9 | -3.719 | 0.051 | air | asphere |
| 10 | 2.407 | 0.385 | 1.544 / 55.9 | element 5, asphere |
| 11 | 3.634 | 0.26 | air | asphere |
| 12 | 2.259 | 0.607 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.493 | -0.28 | air | asphere |
| 14 | infinity | 0.75 | air |  |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.383 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.042637 | 2.0017E-03 | -2.1578E-02 | 5.2613E-02 | -6.8428E-02 | 4.2325E-02 | -1.0755E-02 | 0 |
| 3 | 79.245 | -1.5911E-01 | 3.8136E-01 | -4.9992E-01 | 3.7404E-01 | -1.5335E-01 | 2.5427E-02 | 0 |
| 4 | -42.972 | -1.68E-01 | 4.0431E-01 | -5.1115E-01 | 3.872E-01 | -1.6323E-01 | 2.8607E-02 | 0 |
| 5 | -15.647 | 1.2243E-01 | -2.3634E-01 | 4.8869E-01 | -5.6289E-01 | 3.4401E-01 | -8.1664E-02 | 0 |
| 6 | -66.411 | -1.7453E-02 | -3.9051E-02 | 1.7449E-02 | -4.705E-02 | 3.3188E-02 | -2.7359E-03 | 0 |
| 7 | 46.427 | -9.1934E-02 | 8.8077E-02 | -1.1089E-01 | -1.11E-01 | 3.0609E-01 | -2.0898E-01 | 4.5618E-02 |
| 8 | -0.11607 | -4.0428E-02 | 2.3682E-01 | -4.2494E-01 | 4.0657E-01 | -1.6986E-01 | 1.93E-02 | 0 |
| 9 | -4.0097 | -1.7733E-01 | 2.745E-01 | -2.9924E-01 | 2.1719E-01 | -8.1239E-02 | 1.1645E-02 | 0 |
| 10 | -9.2468 | -4.1967E-02 | 4.3614E-02 | -9.0825E-02 | 5.2345E-02 | -1.6567E-02 | 2.3787E-03 | 0 |
| 11 | -10.204 | -1.334E-02 | 6.9513E-03 | -2.6266E-02 | 1.1498E-02 | -1.696E-03 | 6.9594E-05 | 0 |
| 12 | -1.0396 | -3.7196E-01 | 1.9124E-01 | -5.888E-02 | 1.3483E-02 | -2.2583E-03 | 2.3268E-04 | -1.0543E-05 |
| 13 | -1.201 | -2.9335E-01 | 1.6884E-01 | -7.5273E-02 | 2.2643E-02 | -4.1698E-03 | 4.1779E-04 | -1.7262E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.16 | mm | 0.0166 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.57 | mm | 0.0286 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.48 | mm | 0.0518 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.76 | mm | 0.0541 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.58 | mm | 0.0686 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 11.8 | mm | 0.0944 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -11.21 | mm | 0.0897 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
