# Miniature camera lens, 6 elements, 7.51 mm, f/2.27

- lens: US10466444B2/embodiment-7
- source: US10466444B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.51
- f_number: 2.27
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 7.51 mm at f/2.27, with a half field of 15 degrees.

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
- Half field: 15.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.831 | air | stop |
| 2 | 2.078 | 0.827 | 1.545 / 56.1 | element 1, asphere |
| 3 | 9.214 | 0.03 | air | asphere |
| 4 | 4.631 | 0.22 | 1.669 / 19.5 | element 2, asphere |
| 5 | 2.308 | 0.03 | air | asphere |
| 6 | 2.275 | 0.626 | 1.544 / 56 | element 3, asphere |
| 7 | 5.415 | 0.642 | air | asphere |
| 8 | infinity | 0.553 | air |  |
| 9 | -18.614 | 0.235 | 1.566 / 37.4 | element 4, asphere |
| 10 | 3.209 | 0.315 | air | asphere |
| 11 | infinity | 1.169 | air |  |
| 12 | -4.587 | 0.608 | 1.669 / 19.5 | element 5, asphere |
| 13 | -2.694 | 0.06 | air | asphere |
| 14 | -1.988 | 0.25 | 1.544 / 56 | element 6, asphere |
| 15 | -3.339 | 0.3 | air | asphere |
| 16 | infinity | 0.11 | 1.517 / 64.2 |  |
| 17 | infinity | 0.417 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.23154 | -4.7027E-04 | -3.2095E-03 | 5.0884E-03 | -4.6408E-03 | 1.9539E-03 | -3.3716E-04 | 0 |
| 3 | 19.738 | 1.2542E-01 | -1.3496E-01 | 7.2667E-02 | -1.7994E-02 | 1.6466E-03 | -2.6419E-05 | 0 |
| 4 | -90.525 | 1.893E-01 | -2.4344E-01 | 1.5903E-01 | -5.691E-02 | 1.16E-02 | -1.1004E-03 | 0 |
| 5 | -21.971 | 2.3798E-01 | -2.5677E-01 | 1.4866E-01 | -4.8661E-02 | 1.377E-02 | -2.6408E-03 | 0 |
| 6 | -11.696 | 1.7631E-01 | -8.7204E-02 | -2.0889E-02 | 4.6529E-02 | -1.6498E-02 | 1.3107E-03 | 0 |
| 7 | 8.8606 | -2.4499E-02 | 1.6969E-02 | -1.991E-02 | 9.107E-03 | -2.3565E-03 | 1.47E-04 | 0 |
| 9 | -99 | -2.0143E-01 | 5.7663E-02 | 1.9367E-01 | -6.6482E-01 | 1.0245E+00 | -8.0489E-01 | 2.5546E-01 |
| 10 | -6.1063 | -1.0284E-01 | 7.6856E-02 | 2.4726E-01 | -7.5289E-01 | 1.0772E+00 | -7.7525E-01 | 2.257E-01 |
| 12 | 6.1214 | -3.2602E-02 | 5.6835E-02 | -2.0131E-01 | 2.8173E-01 | -1.9403E-01 | 6.3544E-02 | -7.7874E-03 |
| 13 | 0.48946 | -1.5797E-01 | 2.0919E-01 | -1.9631E-01 | 1.2364E-01 | -4.9345E-02 | 1.0343E-02 | -7.9676E-04 |
| 14 | -7.9265 | -3.3635E-01 | 5.7256E-01 | -5.0576E-01 | 2.4963E-01 | -6.9244E-02 | 1.019E-02 | -6.2279E-04 |
| 15 | -4.8719 | -9.1822E-02 | 2.3392E-01 | -2.3871E-01 | 1.2288E-01 | -3.4896E-02 | 5.2394E-03 | -3.2452E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.51 | mm | 0.03 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.73 | mm | 0.0378 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.15 | mm | 0.0572 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.74 | mm | 0.0539 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.82 | mm | 0.0386 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.65 | mm | 0.0692 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.66 | mm | 0.0773 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
