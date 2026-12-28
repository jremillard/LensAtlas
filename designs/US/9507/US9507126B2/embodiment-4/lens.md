# Miniature camera lens, 6 elements, 3.75 mm, f/1.43

- lens: US9507126B2/embodiment-4
- source: US9507126B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.75
- f_number: 1.43
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 3.75 mm at f/1.43, with a half field of 37.4 degrees.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.213 | air | stop |
| 2 | 3.553 | 0.536 | 1.544 / 55.9 | element 1, asphere |
| 3 | -8.705 | 0.03 | air | asphere |
| 4 | 2.15 | 0.356 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.312 | 0.572 | air | asphere |
| 6 | 5.001 | 1.004 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.322 | 0.259 | air | asphere |
| 8 | -1.141 | 0.39 | 1.639 / 23.5 | element 4, asphere |
| 9 | -1.556 | 0.03 | air | asphere |
| 10 | 1.806 | 0.497 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.531 | 0.469 | air | asphere |
| 12 | 1.875 | 0.396 | 1.639 / 23.5 | element 6, asphere |
| 13 | 1.275 | 0.55 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.305 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.8028 | 4.8738E-03 | -2.7187E-02 | 3.5701E-02 | -3.1913E-02 | 1.4724E-02 | -3.1989E-03 | 0 |
| 3 | -68.551 | -2.442E-03 | 5.1257E-02 | -7.0041E-02 | 4.031E-02 | -1.2744E-02 | 1.3828E-03 | 0 |
| 4 | -6.9276 | -5.473E-02 | 1.2146E-01 | -1.3676E-01 | 8.1557E-02 | -2.8298E-02 | 4.1282E-03 | 0 |
| 5 | -3.5825 | -1.8265E-02 | 5.1118E-02 | -3.8449E-02 | 1.0835E-02 | -9.2118E-04 | -3.5107E-05 | 0 |
| 6 | -85.234 | 6.2719E-02 | -9.9097E-02 | 9.445E-02 | -6.042E-02 | 2.0188E-02 | -2.578E-03 | 0 |
| 7 | -27.091 | -9.7205E-02 | 6.6829E-02 | -1.1242E-01 | 1.1257E-01 | -5.7183E-02 | 1.4247E-02 | -1.4035E-03 |
| 8 | -1.3694 | 2.7087E-01 | -3.8125E-01 | 3.1211E-01 | -1.3062E-01 | 2.7996E-02 | -2.4721E-03 | 0 |
| 9 | -8.7288 | -1.8232E-02 | -8.9681E-02 | 1.0527E-01 | -4.7887E-02 | 1.1137E-02 | -1.0698E-03 | 0 |
| 10 | -1.1653 | 2.6201E-03 | -4.621E-02 | 2.0739E-02 | -7.7998E-03 | 1.6257E-03 | -1.2185E-04 | 0 |
| 11 | -37.048 | 1.8179E-01 | -1.3546E-01 | 4.6526E-02 | -9.6134E-03 | 1.0797E-03 | -5.0109E-05 | 0 |
| 12 | -1.6952 | -2.2537E-01 | 6.7424E-02 | -8.3253E-03 | 1.1293E-03 | -5.4396E-04 | 1.1512E-04 | -7.7869E-06 |
| 13 | -0.79306 | -2.8397E-01 | 1.1748E-01 | -3.9992E-02 | 9.8257E-03 | -1.5457E-03 | 1.3454E-04 | -4.9308E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.75 | mm | 0.015 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.71 | mm | 0.0377 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.31 | mm | 0.0505 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.83 | mm | 0.0306 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.57 | mm | 0.0846 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.33 | mm | 0.0746 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.4 | mm | 0.0672 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
