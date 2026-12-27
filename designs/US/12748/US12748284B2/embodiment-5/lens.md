# Miniature camera lens, 7 elements, 1.278 mm

- lens: US12748284B2/embodiment-5
- source: US12748284B2
- example: Embodiment 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.278
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens
system". It has 7 elements and 12 aspheric surfaces. The focal length is 1.278 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.0939 | 2.0982 | 1.776 / 49.6 | element 1 |
| 2 | 4.1147 | 2.3215 | air |  |
| 3 | -20.5853 | 0.7947 | 1.539 / 56.5 | element 2, asphere |
| 4 | 2.0847 | 2.0949 | air | asphere |
| 5 | -46.0429 | 3.36 | 1.657 / 21.5 | element 3, asphere |
| 6 | -4.4261 | 0.5536 | air | asphere |
| 7 | infinity | 0.3436 | air | stop |
| 8 | 4.6393 | 1.3275 | 1.52 / 74.7 | element 4, asphere |
| 9 | -2.7953 | 0.1724 | air | asphere |
| 10 | 11.8275 | 0.28 | 1.674 / 20.4 | element 5, asphere |
| 11 | 2.165 | 0.2068 | air | asphere |
| 12 | 4.1713 | 2.6477 | 1.539 / 56.5 | element 6, asphere |
| 13 | -2.4277 | 0.1 | air | asphere |
| 14 | -2.4215 | 0.87 | 1.657 / 21.5 | element 7, asphere |
| 15 | -3.0219 | 0.4646 | air | asphere |
| 16 | infinity | 0.4 | 1.519 / 64.2 |  |
| 17 | infinity | 0.4646 | air |  |
| 18 | infinity | 0.4 | 1.519 / 64.2 |  |
| 19 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.86206E+00 | -4.3711E-01 | 1.0665E-01 | -1.793E-02 |
| 4 | 0 | 5.4975E-01 | 2.014E-02 | -1.869E-02 | -3.79E-03 |
| 5 | 0 | -9.545E-02 | -4.39E-03 | 2.8E-04 | 7.1E-04 |
| 6 | 0 | 1.181E-02 | 1.1E-03 | 2.9E-04 | -3E-05 |
| 8 | 0 | -2.869E-02 | -8.61E-03 | -1.72E-03 | -1.8E-04 |
| 9 | 0 | -6.965E-02 | -1.18E-02 | -2.61E-03 | -1.7E-04 |
| 10 | 0 | -3.2926E-01 | 2.512E-02 | 1.42E-03 | 3.3E-04 |
| 11 | 0 | -3.9055E-01 | 1.785E-02 | -2.56E-03 | -2.4E-04 |
| 12 | 0 | -1.125E-02 | -7.34E-03 | 2.02E-03 | -4.6E-04 |
| 13 | 0 | 2.0233E-01 | 9.528E-02 | -2.299E-02 | 6.74E-03 |
| 14 | 0 | 3.1869E-01 | -3.614E-02 | -2.268E-02 | 3.62E-03 |
| 15 | 0 | 6.7508E-01 | -1.4952E-01 | 3.161E-02 | -1.07E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.278 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.0779 | mm | 0.0726 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.4707 | mm | 0.0278 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.2175 | mm | 0.0577 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.575 | mm | 0.0286 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.9771 | mm | 0.0318 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.3136 | mm | 0.0265 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -43.5873 | mm | 0.349 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.8291 | mm | 0.00732 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
