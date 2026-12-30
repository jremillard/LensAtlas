# Miniature camera lens, 6 elements, 3.68 mm, f/2.54

- lens: US12392997B2/embodiment-1
- source: US12392997B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.68
- f_number: 2.54
- half_field_deg: 41.06
- wavelength_um: 0.555
- reading: program

## Description

A miniature camera lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, image
capturing module, and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.68 mm at f/2.54, with a half field of 41.06 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 555 nm (green), see the notes. The Abbe number is as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 394 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.06 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.129 | air | stop in the patent, stop |
| 2 | 1.613 | 0.759 | 1.546 / 56.14 | 1 in the patent, element 1, asphere |
| 3 | infinity | 0.05 | air | 2 in the patent, asphere |
| 4 | infinity | 0.25 | 1.546 / 56.14 | 3 in the patent, element 2, asphere |
| 5 | 7.915 | 0.093 | air | 4 in the patent, asphere |
| 6 | -20.75 | 0.28 | 1.666 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | -40.475 | 0.238 | air | 6 in the patent, asphere |
| 8 | -79.355 | 0.29 | 1.645 / 23.54 | 7 in the patent, element 4, asphere |
| 9 | 4.767 | 0.192 | air | 8 in the patent, asphere |
| 10 | 3.2 | 0.666 | 1.546 / 56.14 | 9 in the patent, element 5, asphere |
| 11 | -2.685 | 0.328 | air | 10 in the patent, asphere |
| 12 | 563.27 | 0.326 | 1.546 / 56.14 | 11 in the patent, element 6, asphere |
| 13 | 1.249 | 0.31 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.518 / 64.17 | 13 in the patent |
| 15 | infinity | 0.408 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.6198 | 1.1936E-01 | -3.0613E-03 | -5.0869E-01 | 2.2954E+00 | -5.3919E+00 | 6.5558E+00 | -3.2594E+00 |
| 3 | 1 | 3.6869E-02 | -5.125E-01 | 4.5843E+00 | -2.4375E+01 | 7.5584E+01 | -1.4024E+02 | 1.5505E+02 |
| 4 | 1 | 3.2258E-02 | -1.9135E-01 | 8.1092E-02 | 8.242E+00 | -6.1183E+01 | 1.9924E+02 | -3.3615E+02 |
| 5 | -50 | -1.1334E-01 | -1.4635E-01 | -2.1782E+00 | 1.5945E+01 | -5.7803E+01 | 1.1705E+02 | -1.2117E+02 |
| 6 | 30 | -4.2808E-02 | -4.1251E-01 | -3.6638E-01 | 7.6378E+00 | -2.9619E+01 | 6.1589E+01 | -6.4964E+01 |
| 7 | -50 | 1.097E-01 | -2.6859E-01 | 6.1508E-01 | -4.5595E-01 | 1.7876E-01 | -4.2137E-02 | 0 |
| 8 | 50 | -1.2951E-01 | 4.8684E-01 | -2.2834E+00 | 7.8221E+00 | -1.7576E+01 | 2.5309E+01 | -2.2717E+01 |
| 9 | -19.99 | -2.4089E-01 | 2.6803E-01 | -2.7059E-01 | 2.4577E-01 | -7.8124E-02 | -1.2314E-01 | 1.4792E-01 |
| 10 | -11.302 | -6.4338E-03 | -2.317E-01 | 5.203E-01 | -7.4016E-01 | 6.7761E-01 | -3.9778E-01 | 1.4105E-01 |
| 11 | -37.576 | 1.1234E-02 | -4.248E-02 | 4.7069E-02 | -9.0827E-03 | -1.5733E-02 | 1.1829E-02 | -3.5652E-03 |
| 12 | -15.017 | -3.9618E-01 | 2.195E-01 | -3.3018E-02 | -7.2916E-03 | 2.5762E-03 | 8.0434E-05 | -1.2311E-04 |
| 13 | -7.9842 | -2.2194E-01 | 1.7054E-01 | -9.9184E-02 | 4.2828E-02 | -1.3315E-02 | 2.7878E-03 | -3.6474E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | -9.4868E+01 | 2.4857E+01 |
| 4 | 2.8764E+02 | -9.8988E+01 |
| 5 | 4.9545E+01 | 0 |
| 6 | 2.677E+01 | 0 |
| 7 | 0 | 0 |
| 8 | 1.1575E+01 | -2.5654E+00 |
| 9 | -6.2327E-02 | 9.5591E-03 |
| 10 | -2.697E-02 | 2.1132E-03 |
| 11 | 5.0866E-04 | -2.8226E-05 |
| 12 | 1.8116E-05 | -8.7338E-07 |
| 13 | 2.6738E-05 | -8.3712E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.68 | mm | 0.0147 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.95 | mm | 0.0236 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.5 | mm | 0.116 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -64.25 | mm | 0.514 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.97 | mm | 0.0558 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.79 | mm | 0.0223 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.29 | mm | 0.0183 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: object distance.
- Index: The text says that focal length, refractive index and Abbe number are values at 555 nm.
