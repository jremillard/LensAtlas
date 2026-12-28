# Miniature camera lens, 4 elements, 2.24 mm, f/2.8

- lens: US8411377B2/table-22
- source: US8411377B2
- example: Table 22, TABLE-US-00022 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.24
- f_number: 2.8
- half_field_deg: 35.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for image
photographing". It has 4 elements and 8 aspheric surfaces. The focal length is 2.24 mm at f/2.8,
with a half field of 35.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.30836 | 0.421 | 1.534 / 55.1 | element 1, asphere |
| 2 | 2.55616 | 0.188 | air | asphere |
| 3 | infinity | 0.177 | air | stop |
| 4 | -13.5038 | 0.418 | 1.534 / 55.1 | element 2, asphere |
| 5 | -1.67491 | 0.2 | air | asphere |
| 6 | -0.84806 | 0.512 | 1.534 / 55.1 | element 3, asphere |
| 7 | -0.5142 | 0.07 | air | asphere |
| 8 | -9.2702 | 0.612 | 1.614 / 25.6 | element 4, asphere |
| 9 | 1.04944 | 0.4 | air | asphere |
| 10 | infinity | 0.2 | 1.517 / 64.2 |  |
| 11 | infinity | 0.304 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4.51398 | 3.78994E-01 | -7.81723E-01 | 4.65682E+00 | -1.49151E+01 | 2.43889E+01 | -1.64213E+01 |
| 2 | 20.2287 | 1.37584E-02 | -1.11765E-01 | -7.19402E+00 | 3.33881E+01 | -6.10195E+01 | -5.08232E+01 |
| 4 | -1 | -5.55188E-01 | 7.65457E-01 | -1.16918E+01 | 2.70203E+01 | -4.46606E+00 | -3.618E+02 |
| 5 | -0.027245 | -5.08557E-01 | -2.04956E-01 | 1.68149E+00 | 3.59369E-01 | -1.49787E+01 | 1.86104E+01 |
| 6 | -1.88476 | -8.3283E-01 | 3.97238E+00 | -1.64256E+01 | 5.25719E+01 | -7.47312E+01 | 3.80886E+01 |
| 7 | -2.87962 | -9.34856E-01 | 2.27414E+00 | -4.18205E+00 | 3.76182E+00 | -1.00885E+00 | 1.18842E+00 |
| 8 | -50 | 8.08533E-02 | -5.50046E-01 | 2.52386E-01 | -1.03876E-01 | -2.54336E-02 | 4.88813E-03 |
| 9 | -10.25 | -1.17097E-01 | 5.74866E-02 | -7.65647E-02 | 4.94615E-02 | -1.54741E-02 | 1.74973E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.24 | mm | 0.00896 | printed | TABLE-US-00022 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.5 | mm | 0.051 | printed | TABLE-US-00022 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.54 | mm | 0.0283 | printed | TABLE-US-00022 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.6 | mm | 0.051 | printed | TABLE-US-00022 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.5 | mm | 0.051 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
