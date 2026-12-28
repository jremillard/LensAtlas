# Wide-angle lens, 6 elements, 1.27 mm, f/2.38

- lens: US9606327B2/embodiment-2
- source: US9606327B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.27
- f_number: 2.38
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Lens system, image capturing unit
and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length is 1.27 mm at
f/2.38, with a half field of 55 degrees.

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
- Half field: 55.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.249 | 0.24 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.573 | 0.676 | air | asphere |
| 3 | infinity | 0.015 | air | stop |
| 4 | 3.41 | 0.216 | 1.633 / 23.4 | element 2, asphere |
| 5 | 2.371 | 0.048 | air | asphere |
| 6 | -6.501 | 0.463 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.883 | 0.035 | air | asphere |
| 8 | 1.968 | 0.59 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.843 | 0.162 | air | asphere |
| 10 | -0.349 | 0.25 | 1.633 / 23.4 | element 5, asphere |
| 11 | -1.091 | 0.339 | air | asphere |
| 12 | 0.714 | 0.256 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.96 | 0.35 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.246 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 8.6327E-01 | -1.6889E+00 | 2.0138E+00 | -9.6607E-01 | -5.1757E-01 | 8.6486E-01 | -3.1387E-01 |
| 2 | -44.496 | 2.1618E+00 | -6.1795E+00 | 1.2752E+01 | -1.9248E+01 | 3.0029E+01 | -3.9427E+01 | 2.1191E+01 |
| 4 | -31.114 | -8.9777E-01 | -4.156E+00 | 2.464E+01 | -1.7759E+02 | -1.744E-12 | 0 | 0 |
| 5 | -37.751 | -1.5737E-02 | -3.652E+00 | 6.5791E+00 | 1.4561E+00 | -6.1967E+01 | -3.1787E-13 | 0 |
| 6 | -2.5526 | 5.3929E-01 | -6.3771E-01 | 5.0817E+00 | -1.3467E+01 | 1.3258E+01 | 0 | 0 |
| 7 | -0.77429 | -1.2241E+00 | 8.6909E+00 | -3.8944E+01 | 9.7362E+01 | -8.1776E+01 | 0 | 0 |
| 8 | -89.679 | 1.993E-01 | -5.9724E-01 | 1.0035E+00 | -7.3762E-01 | -2.5313E-02 | 0 | 0 |
| 9 | -0.15889 | 2.2065E+00 | -6.9258E+00 | 1.3331E+01 | -1.3476E+01 | 5.8272E+00 | 0 | 0 |
| 10 | -2.8197 | 2.0327E+00 | -7.0631E+00 | 1.3473E+01 | -1.6291E+01 | 1.1315E+01 | -3.6326E+00 | 0 |
| 11 | -0.44558 | 1.2142E+00 | -1.2482E+00 | 4.0414E-01 | 4.0739E-01 | -4.5463E-01 | 1.3108E-01 | 0 |
| 12 | -9.3513 | 9.414E-01 | -6.0599E+00 | 1.5863E+01 | -2.5124E+01 | 2.3415E+01 | -1.1731E+01 | 2.4196E+00 |
| 13 | -11.324 | 6.3442E-01 | -1.9021E+00 | 2.7268E+00 | -2.5667E+00 | 1.5276E+00 | -5.1705E-01 | 7.4633E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.27 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.45 | mm | 0.0276 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.38 | mm | 0.107 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.83 | mm | 0.0146 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.17 | mm | 0.00936 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -0.93 | mm | 0.00744 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 1.93 | mm | 0.0154 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
