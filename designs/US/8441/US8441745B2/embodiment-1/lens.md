# Miniature camera lens, 4 elements, 1.34 mm, f/2.85

- lens: US8441745B2/embodiment-1
- source: US8441745B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.34
- f_number: 2.85
- half_field_deg: 43.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens assembly for
image taking". It has 4 elements and 8 aspheric surfaces. The focal length is 1.34 mm at f/2.85,
with a half field of 43.9 degrees.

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
- Half field: 43.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.7809 | 0.638 | 1.544 / 55.9 | element 1, asphere |
| 2 | 8.3899 | 0.356 | air | asphere |
| 3 | infinity | 0.054 | air | stop |
| 4 | -0.91334 | 0.363 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.96334 | 0.035 | air | asphere |
| 6 | 1.1631 | 0.841 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.44914 | 0.128 | air | asphere |
| 8 | -0.28192 | 0.267 | 1.634 / 23.8 | element 4, asphere |
| 9 | -0.65109 | 0.4 | air | asphere |
| 10 | infinity | 0.4 | 1.516 / 64.1 |  |
| 11 | infinity | 0.424 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1 | 3.33566E-01 | -2.63127E-01 | 1.74632E-01 | -4.92521E-02 | 0 | 0 |
| 2 | -32.324 | 9.24106E-01 | -1.69371E+00 | 4.06471E+00 | -5.90357E+00 | 0 | 0 |
| 4 | 2.69685 | 6.27396E-02 | -2.58577E+00 | 7.91749E+01 | -8.5944E+02 | -4.83399E-08 | -3.55905E-08 |
| 5 | 1.83465 | -1.72933E+00 | 1.39972E+01 | -4.95475E+01 | 5.30589E+01 | -4.66172E-08 | -3.4831E-08 |
| 6 | -35.2711 | 4.40605E-01 | -6.12107E-01 | 8.14502E-01 | -2.40426E-01 | 0 | 0 |
| 7 | -2.85653 | -8.58778E-01 | 1.58898E+00 | -6.1768E-01 | 7.95198E-01 | 0 | 0 |
| 8 | -2.03259 | 5.02242E-01 | -8.45251E-01 | 1.22365E+00 | -6.57895E-01 | 0 | 0 |
| 9 | -3.54738 | 1.0724E+00 | -1.28394E+00 | 7.79848E-01 | -2.35826E-01 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.34 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.19 | mm | 0.0495 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 20.75 | mm | 0.166 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.73 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.09 | mm | 0.00872 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
