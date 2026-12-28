# Wide-angle lens, 6 elements, 1.25 mm, f/1.84

- lens: US9952410B2/embodiment-10
- source: US9952410B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.25
- f_number: 1.84
- half_field_deg: 86
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.25 mm at f/1.84, with a half field of 86 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 86.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33.887 | 0.3 | 1.515 / 56.5 | element 1, asphere |
| 2 | 1.309 | 1.251 | air | asphere |
| 3 | -2.57 | 1.035 | 1.65 / 21.5 | element 2, asphere |
| 4 | -2.737 | 1.094 | air | asphere |
| 5 | 2.314 | 0.63 | 1.544 / 55.9 | element 3, asphere |
| 6 | -2.122 | -0.18 | air | asphere |
| 7 | infinity | 0.512 | air | stop |
| 8 | -8.211 | 0.634 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.118 | 0.068 | air | asphere |
| 10 | -1.591 | 0.3 | 1.66 / 20.4 | element 5, asphere |
| 11 | 2.69 | 0.08 | air | asphere |
| 12 | -7.121 | 0.655 | 1.515 / 56.5 | element 6, asphere |
| 13 | -1.564 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.665 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -67.562 | 3.2461E-03 | -4.1018E-04 | 3.4957E-05 | -1.0305E-06 | 0 | 0 |
| 2 | -0.80512 | -5.5118E-02 | 2.2188E-02 | -1.2893E-02 | 4.1339E-03 | 0 | 0 |
| 3 | 0.91837 | -7.5963E-02 | 5.9188E-02 | -4.5652E-03 | -4.5519E-03 | 8.9159E-04 | 0 |
| 4 | 2.0001 | 3.7486E-03 | 2.4863E-02 | 8.2182E-03 | -7.5495E-03 | 1.6933E-03 | 0 |
| 5 | -16.88 | 9.604E-02 | -2.9999E-02 | -3.3028E-01 | 5.8213E-01 | -3.8331E-01 | 0 |
| 6 | -11.02 | -1.412E-01 | 1.6389E-01 | -2.3382E-01 | 1.4269E-01 | -6.5929E-02 | 0 |
| 8 | 30.041 | 2.3778E-02 | 3.247E-01 | -1.0637E+00 | 1.3391E+00 | -6.8491E-01 | 0 |
| 9 | -0.95947 | 8.1054E-01 | -1.774E+00 | 1.6378E+00 | -6.7668E-01 | 5.3425E-02 | 0 |
| 10 | -0.48558 | 5.0547E-01 | -1.8106E+00 | 2.5153E+00 | -1.7253E+00 | 4.7107E-01 | 0 |
| 11 | -42.864 | -1.3969E-03 | -5.8791E-02 | -4.6916E-02 | 9.5415E-02 | -3.8962E-02 | 0 |
| 12 | 33.765 | 1.8013E-01 | 4.9222E-01 | -1.3926E+00 | 1.2014E+00 | -3.772E-01 | 1.9647E-02 |
| 13 | -3.6373 | 1.666E-01 | 1.0181E-01 | 1.762E-01 | -5.7826E-01 | 4.4334E-01 | -1.0929E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.25 | mm | 0.006 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.44 | mm | 0.0195 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 44.92 | mm | 0.359 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.14 | mm | 0.0171 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.31 | mm | 0.0185 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.47 | mm | 0.0118 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.75 | mm | 0.03 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
