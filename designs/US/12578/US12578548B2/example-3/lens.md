# Wide-angle lens, 6 elements, 1.37 mm, f/2

- lens: US12578548B2/example-3
- source: US12578548B2
- example: Example 3, TABLE-US-00008 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.37
- f_number: 2
- half_field_deg: 95
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by an unnamed owner from the patent "Optical lens assembly and photographing
module". It has 6 elements and 8 aspheric surfaces. The focal length is 1.37 mm at f/2, with a half
field of 95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.868 | 0.6 | 1.60 / 65.5 | element 1 |
| 2 | 1.998 | 1.394 | air |  |
| 3 | 11.051 | 0.6 | 1.54 / 56.0 | element 2, asphere |
| 4 | 1.685 | 0.82 | air | asphere |
| 5 | -9.684 | 0.749 | 1.95 / 17.9 | element 3 |
| 6 | -4.051 | 0.369 | air |  |
| 7 | infinity | 0.603 | air | stop |
| 8 | 4.754 | 1.292 | 1.54 / 56.0 | element 4, asphere |
| 9 | -2.336 | 0.1 | air | asphere |
| 10 | -15.535 | 0.6 | 1.67 / 19.2 | element 5, asphere |
| 11 | 2.044 | 0.155 | air | asphere |
| 12 | 2.221 | 1.94 | 1.54 / 56.0 | element 6, asphere |
| 13 | -2.511 | 1.149 | air | asphere |
| 14 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.622 | air |  |
| 16 | infinity | 0.4 | 1.52 / 64.2 | filter or cover glass |
| 17 | infinity | 0.526 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.0165E-02 | -3.3934E-03 | 2.1572E-04 | 0 | 0 | 0 |
| 4 | 0 | 3.0894E-02 | 6.8985E-03 | -4.0957E-03 | 0 | 0 | 0 |
| 8 | 0 | 1.6471E-02 | 1.4406E-03 | -2.1907E-04 | 0 | 0 | 0 |
| 9 | 0 | -3.4606E-02 | 1.9038E-02 | -2.7559E-03 | 0 | 0 | 0 |
| 10 | 0 | -9.6853E-02 | 1.0546E-02 | -3.6652E-03 | 0 | 0 | 0 |
| 11 | 0 | -8.6384E-02 | 1.4204E-02 | -2.5953E-03 | 0 | 0 | 0 |
| 12 | 0 | -5.3198E-02 | 8.4119E-03 | -2.1512E-03 | 2.2608E-04 | -8.5593E-06 | -7.1081E-06 |
| 13 | 0 | 1.1557E-03 | 5.3312E-04 | 7.6333E-04 | -2.4666E-04 | 5.9705E-05 | -7.6087E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.37 | mm | 0.0307 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 56.0,
  1.671 for 1.67 / 19.2 the focal length is 1.375 mm and the rays meet; with the printed ones it is
  1.394 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
