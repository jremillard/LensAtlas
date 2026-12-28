# Miniature camera lens, 7 elements, 4.46 mm, f/1.8

- lens: US10502931B2/embodiment-8
- source: US10502931B2
- example: Embodiment 8, TABLE-US-00028 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.46
- f_number: 1.8
- half_field_deg: 32.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image picking-up system,
image capturing apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The
focal length is 4.46 mm at f/1.8, with a half field of 32.9 degrees.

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
- Half field: 32.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.661 | 0.177 | 1.639 / 23.2 | element 1, asphere |
| 2 | 22.859 | 0.053 | air | asphere |
| 3 | 2.609 | 0.267 | 1.544 / 55.9 | element 2, asphere |
| 4 | 2.714 | 0.275 | air | asphere |
| 5 | infinity | 0.092 | air | stop |
| 6 | 2.38 | 0.824 | 1.544 / 55.9 | element 3, asphere |
| 7 | -6.598 | 0.051 | air | asphere |
| 8 | 24.553 | 0.712 | 1.671 / 19.5 | element 4, asphere |
| 9 | 3.515 | 0.398 | air | asphere |
| 10 | 5.961 | 0.267 | 1.511 / 56.8 | element 5, asphere |
| 11 | 4.616 | 0.358 | air | asphere |
| 12 | 8.3 | 0.995 | 1.544 / 55.9 | element 6, asphere |
| 13 | -2.147 | 0.411 | air | asphere |
| 14 | -4.801 | 0.448 | 1.534 / 55.9 | element 7, asphere |
| 15 | 1.867 | 0.4 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.262 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -34.934 | 6.7354E-03 | -1.2806E-02 | 7.5696E-03 | -1.1094E-03 | 0 | 0 | 0 |
| 2 | -42.229 | 8.9869E-03 | -1.6777E-02 | 9.5872E-03 | -1.3135E-03 | 0 | 0 | 0 |
| 3 | -0.88012 | -5.7022E-02 | 1.8073E-02 | -1.6556E-02 | 4.7881E-03 | 0 | 0 | 0 |
| 4 | -0.5718 | -9.8243E-02 | 3.596E-02 | -2.1159E-02 | 6.1334E-03 | 0 | 0 | 0 |
| 6 | -5.6518 | 9.3666E-03 | -1.4238E-02 | 2.8342E-03 | -6.2964E-04 | 0 | 0 | 0 |
| 7 | -90 | -3.7682E-02 | -1.4261E-02 | 1.353E-02 | -5.4354E-03 | 6.5566E-04 | 0 | 0 |
| 8 | -27.82 | 4.4672E-03 | -2.667E-02 | 2.7706E-02 | -1.1612E-02 | 2.2085E-03 | -1.138E-04 | 0 |
| 9 | 3.6556 | -2.9255E-02 | 1.6776E-02 | -1.472E-02 | 8.9558E-03 | -2.0076E-03 | 0 | 0 |
| 10 | -89.992 | -7.3597E-02 | -4.9627E-03 | 2.99E-02 | -6.3732E-03 | -4.1913E-04 | 0 | 0 |
| 11 | -18.543 | -8.6835E-02 | 1.5225E-02 | 4.0614E-03 | 1.3227E-02 | -7.7922E-03 | 1.1034E-03 | 0 |
| 12 | 11.565 | 6.2553E-03 | -2.8197E-02 | 6.9331E-03 | 3.9998E-03 | -3.137E-03 | 8.2779E-04 | -8.2439E-05 |
| 13 | -5.4313 | 4.813E-02 | -5.8892E-02 | 2.9547E-02 | -1.1715E-02 | 3.2458E-03 | -5.6477E-04 | 4.927E-05 |
| 14 | -32.574 | -6.2446E-02 | -4.6059E-02 | 4.1114E-02 | -1.6148E-02 | 3.0402E-03 | -2.0182E-04 | -2.066E-06 |
| 15 | -4.6563 | -7.8432E-02 | 2.8195E-02 | -7.36E-03 | 1.3201E-03 | -1.7136E-04 | 1.432E-05 | -5.5181E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.46 | mm | 0.0178 | printed | TABLE-US-00028 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -91.49 | mm | 0.732 | printed | TABLE-US-00028 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 65.57 | mm | 0.525 | printed | TABLE-US-00028 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.32 | mm | 0.0266 | printed | TABLE-US-00028 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.2 | mm | 0.051 | printed | TABLE-US-00028 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -42.95 | mm | 0.344 | printed | TABLE-US-00028 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.24 | mm | 0.0259 | printed | TABLE-US-00028 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.46 | mm | 0.0197 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
