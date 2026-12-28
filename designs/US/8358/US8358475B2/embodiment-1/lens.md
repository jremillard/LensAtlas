# Miniature camera lens, 4 elements, 4.28 mm, f/2.85

- lens: US8358475B2/embodiment-1
- source: US8358475B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.28
- f_number: 2.85
- half_field_deg: 33.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 4.28 mm at f/2.85, with a
half field of 33.3 degrees.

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
- Half field: 33.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.169 | air | stop |
| 2 | 1.46043 | 0.557 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.72529 | 0.05 | air | asphere |
| 4 | 3.1962 | 0.3 | 1.632 / 23.4 | element 2, asphere |
| 5 | 3.2419 | 0.86 | air | asphere |
| 6 | -0.86473 | 0.395 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.96427 | 0.162 | air | asphere |
| 8 | 1.87219 | 0.662 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.70185 | 1 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.716 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.695869 | 5.7342E-03 | -1.00146E-02 | 1.2311E-01 | -4.06945E-01 | 1.9339E-01 | 1.39943E-01 | -3.32217E-01 |
| 3 | -1 | -5.33671E-01 | -3.60266E-02 | 6.00625E-01 | -3.61951E-01 | -1.98789E-01 | -9.49336E-02 | 1.9685E-01 |
| 4 | -1 | -5.04292E-01 | 8.52542E-02 | 5.82525E-01 | -1.5254E-01 | -1.80119E-01 | -5.28239E-01 | 5.99525E-01 |
| 5 | -19.0958 | 1.30308E-02 | 1.66116E-01 | 1.66505E-01 | -4.02273E-01 | 4.08541E-01 | 1.53861E-02 | -2.09721E-01 |
| 6 | -4.73993 | -6.45941E-01 | 6.37735E-01 | -5.40412E-01 | 2.69392E-01 | 1.30774E-01 | 1.72731E-01 | -3.37538E-01 |
| 7 | -0.643389 | -1.01404E-01 | 1.34686E-01 | -1.15553E-01 | 1.38644E-01 | 4.51398E-03 | -4.14861E-02 | 5.20903E-03 |
| 8 | -16.6996 | -7.10174E-02 | 4.24423E-02 | -1.26548E-02 | 9.73565E-04 | 2.61978E-04 | -4.84819E-05 | 1.42624E-06 |
| 9 | -8.92465 | -7.19955E-02 | 2.4597E-02 | -5.22922E-03 | 4.18655E-04 | -2.54288E-06 | 4.7522E-07 | -1.7395E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.28 | mm | 0.0171 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.01 | mm | 0.0401 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 101.28 | mm | 0.81 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 38.64 | mm | 0.309 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 93.02 | mm | 0.744 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
