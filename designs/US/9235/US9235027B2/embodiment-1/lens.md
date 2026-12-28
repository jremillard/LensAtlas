# Miniature camera lens, 6 elements, 3.8 mm, f/2.08

- lens: US9235027B2/embodiment-1
- source: US9235027B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8
- f_number: 2.08
- half_field_deg: 36.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.8 mm at f/2.08, with a
half field of 36.4 degrees.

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
- Half field: 36.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.308 | air | stop |
| 2 | 1.544 | 0.521 | 1.56 / 57 | element 1, asphere |
| 3 | 6.768 | 0.086 | air | asphere |
| 4 | 2.655 | 0.231 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.607 | 0.35 | air | asphere |
| 6 | -100 | 0.651 | 1.56 / 57 | element 3, asphere |
| 7 | -2.722 | 0.274 | air | asphere |
| 8 | -0.844 | 0.334 | 1.639 / 23.5 | element 4, asphere |
| 9 | -1.219 | 0.04 | air | asphere |
| 10 | 1.607 | 0.456 | 1.56 / 57 | element 5, asphere |
| 11 | 3.767 | 0.566 | air | asphere |
| 12 | -2.984 | 0.3 | 1.535 / 55.7 | element 6, asphere |
| 13 | 8.854 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.418 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.021401 | 6.8318E-03 | 2.8743E-02 | -4.513E-02 | 5.9783E-02 | -1.4434E-02 | 8.8853E-03 | -2.0347E-02 |
| 3 | 6.9538 | -1.2529E-01 | 3.0413E-01 | -3.8453E-01 | 2.5598E-01 | -6.7606E-02 | -1.8534E-02 | -3.2119E-02 |
| 4 | -30 | -9.8015E-02 | 1.9953E-01 | -1.7897E-01 | 2.7044E-02 | -3.1241E-02 | 1.1327E-02 | -3.2528E-02 |
| 5 | -4.5836 | -4.6191E-02 | 2.1559E-01 | -1.3114E-01 | 5.2874E-03 | 2.3484E-02 | 8.1069E-03 | 1.1692E-02 |
| 6 | -1 | -8.5616E-02 | 2.2194E-02 | -9.7451E-02 | 9.234E-02 | -1.898E-02 | 5.1793E-02 | -1.5479E-02 |
| 7 | 3.5871 | -4.187E-02 | 8.1512E-02 | -2.0117E-01 | 3.2118E-01 | -3.1994E-01 | 1.9621E-01 | -4.7365E-02 |
| 8 | -3.3648 | -7.7136E-03 | 3.3032E-02 | 1.3678E-02 | -4.9487E-03 | 2.3828E-04 | -6.5211E-04 | -3.3352E-04 |
| 9 | -0.96881 | 9.5925E-02 | -1.4022E-02 | 2.4878E-02 | -6.3796E-03 | -5.5688E-04 | 6.746E-05 | 0 |
| 10 | -12.088 | 4.3129E-02 | -1.7447E-01 | 1.5175E-01 | -8.1992E-02 | 2.4872E-02 | -3.7222E-03 | 2.1334E-04 |
| 11 | -5.8362 | 3.4506E-02 | -1.4347E-01 | 1.0829E-01 | -4.6927E-02 | 1.2456E-02 | -1.8681E-03 | 1.1825E-04 |
| 12 | 0.36605 | -8.568E-03 | -7.9235E-02 | 7.6894E-02 | -2.8218E-02 | 5.2193E-03 | -4.7983E-04 | 1.7237E-05 |
| 13 | -1 | -8.3979E-02 | -1.3747E-02 | 3.173E-02 | -1.4845E-02 | 3.2608E-03 | -3.4239E-04 | 1.3814E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.45 | mm | 0.0276 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.97 | mm | 0.0558 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.99 | mm | 0.0399 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.57 | mm | 0.0526 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.65 | mm | 0.0372 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.14 | mm | 0.0331 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
