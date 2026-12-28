# Miniature camera lens, 4 elements, 1.6 mm, f/2.05

- lens: US8879168B1/embodiment-1
- source: US8879168B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.6
- f_number: 2.05
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system,
imaging device and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
1.6 mm at f/2.05, with a half field of 44 degrees.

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
- Half field: 44.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.02 | air | stop |
| 2 | 1.836 | 0.354 | 1.544 / 55.9 | element 1, asphere |
| 3 | -3.809 | 0.167 | air | asphere |
| 4 | -14.578 | 0.255 | 1.634 / 23.8 | element 2, asphere |
| 5 | 6.967 | 0.087 | air | asphere |
| 6 | -1.176 | 0.573 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.473 | 0.05 | air | asphere |
| 8 | 1.344 | 0.369 | 1.634 / 23.8 | element 4, asphere |
| 9 | 0.5 | 0.4 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.229 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -8.3274 | -9.4059E-02 | -1.8379E+00 | 5.2451E+00 | -3.1032E+01 | 0 | 0 | 0 |
| 3 | -1 | -1.1439E+00 | -8.3102E-01 | 1.763E-01 | 1.1498E+00 | 0 | 0 | 0 |
| 4 | 10 | -1.9074E+00 | 8.3705E-01 | -3.8869E+01 | 2.245E+02 | -3.2168E+02 | 0 | 0 |
| 5 | -90 | -7.122E-01 | 1.3308E+00 | -9.1289E-01 | -1.5698E+00 | 0 | 0 | 0 |
| 6 | -5.3421 | -2.6272E-01 | 4.8404E+00 | -7.6619E+00 | -2.1763E+01 | 8.8738E+01 | -1.1142E+02 | 4.6554E+01 |
| 7 | -1.9395 | -3.7834E-01 | 1.3641E+00 | -5.2469E+00 | 1.2705E+01 | -1.1792E+01 | 3.6291E+00 | 0 |
| 8 | -39.488 | 3.0136E-01 | -1.2162E+00 | 1.4877E+00 | -8.6813E-01 | 6.5819E-02 | 1.1454E-01 | -2.8314E-02 |
| 9 | -5.3443 | -8.2354E-02 | -1.13E-01 | 1.8295E-01 | -1.3073E-01 | 4.9965E-02 | -1.1058E-02 | 1.1206E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.6 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.33 | mm | 0.0186 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.4 | mm | 0.0592 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.13 | mm | 0.00904 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.51 | mm | 0.0121 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
