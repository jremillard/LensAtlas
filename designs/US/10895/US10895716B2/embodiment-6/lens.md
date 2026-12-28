# Infrared lens, 6 elements, 6.2 mm, f/2.22

- lens: US10895716B2/embodiment-6
- source: US10895716B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: infrared lens
- elements: 6
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 6.2
- f_number: 2.22
- half_field_deg: 21.9
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 6
elements and 12 aspheric surfaces. The focal length is 6.2 mm at f/2.22, with a half field of 21.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6 | air | stop |
| 2 | 1.71 | 0.975 | 1.536 / 56.1 | element 1, asphere |
| 3 | 98.966 | 0.033 | air | asphere |
| 4 | 6.865 | 0.22 | 1.657 / 18.7 | element 2, asphere |
| 5 | 2.592 | 0.427 | air | asphere |
| 6 | 5.273 | 0.459 | 1.567 / 28.2 | element 3, asphere |
| 7 | 7.295 | 0.184 | air | asphere |
| 8 | infinity | 0.507 | air |  |
| 9 | -6.165 | 0.305 | 1.657 / 18.7 | element 4, asphere |
| 10 | -4.78 | 0.035 | air | asphere |
| 11 | -5.06 | 0.25 | 1.617 / 23.5 | element 5, asphere |
| 12 | 100 | 1.063 | air | asphere |
| 13 | -5.089 | 0.448 | 1.657 / 18.7 | element 6, asphere |
| 14 | 100 | 0.28 | air | asphere |
| 15 | infinity | 0.21 | 1.508 / 64.2 |  |
| 16 | infinity | 0.304 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.28406 | 2.7337E-03 | 1.2331E-03 | -7.5308E-03 | 4.5275E-03 | -1.9991E-03 | 2.2936E-04 | 0 |
| 3 | 90 | -1.5884E-01 | 2.5022E-01 | -1.7147E-01 | 5.1716E-02 | -3.9104E-03 | -7.4734E-04 | 0 |
| 4 | -89.721 | -1.5438E-01 | 2.7101E-01 | -7.53E-02 | -7.1612E-02 | 5.3627E-02 | -1.0637E-02 | 0 |
| 5 | -7.2971 | 8.6954E-04 | 1.4122E-01 | -2.8115E-03 | 4.1264E-02 | -5.563E-02 | 1.0543E-02 | 0 |
| 6 | 16.442 | -2.9431E-02 | 5.0717E-02 | 4.6773E-02 | -1.6348E-02 | -1.5705E-02 | 9.2633E-03 | 0 |
| 7 | 24.552 | -6.1922E-02 | 6.0851E-03 | 6.9996E-02 | -8.9916E-02 | 4.5211E-02 | -6.3122E-03 | 0 |
| 9 | 28.143 | -1.9934E-01 | 1.0247E-01 | -1.3672E+00 | 4.3185E+00 | -6.8613E+00 | 5.2142E+00 | -1.4837E+00 |
| 10 | 13.043 | -3.0767E-01 | 1.269E-01 | 5.984E-01 | -1.5275E+00 | 1.3437E+00 | -4.6812E-01 | 5.3324E-02 |
| 11 | -1.0283 | -3.3013E-01 | 5.2391E-01 | 1.8143E-01 | -1.5456E+00 | 1.298E+00 | 4.8348E-01 | -1.2762E+00 |
| 12 | -90 | -1.0964E-01 | 3.2569E-01 | -5.1588E-01 | 4.3337E-01 | -2.0774E-01 | 5.6546E-02 | -7.9379E-03 |
| 13 | -90 | -2.1912E-01 | 2.98E-01 | -3.1063E-01 | 2.2886E-01 | -1.1483E-01 | 3.7829E-02 | -7.7445E-03 |
| 14 | 7.6602 | -1.703E-01 | 1.8889E-01 | -1.6383E-01 | 9.6499E-02 | -3.8568E-02 | 1.0281E-02 | -1.7587E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 6.9548E-01 | -1.3024E-01 |
| 12 | 3.9834E-04 | 0 |
| 13 | 8.8991E-04 | -4.3835E-05 |
| 14 | 1.7578E-04 | -7.8114E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.23 | mm | 0.0258 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.46 | mm | 0.0517 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 31.02 | mm | 0.248 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 29.76 | mm | 0.238 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.8 | mm | 0.0624 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.35 | mm | 0.0588 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
