# Miniature camera lens, 6 elements, 2.6 mm, f/2.45

- lens: US9557530B2/embodiment-8
- source: US9557530B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.6
- f_number: 2.45
- half_field_deg: 40.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile device". It has 6 elements and 12 aspheric surfaces. The
focal length is 2.6 mm at f/2.45, with a half field of 40.7 degrees.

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
- Half field: 40.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop |
| 2 | 2.278 | 0.325 | 1.542 / 62.9 | element 1, asphere |
| 3 | 2.486 | 0.03 | air | asphere |
| 4 | 1.226 | 0.224 | 1.544 / 55.9 | element 2, asphere |
| 5 | 1.301 | 0.059 | air | asphere |
| 6 | 1.034 | 0.215 | 1.544 / 55.9 | element 3, asphere |
| 7 | 1.101 | 0.132 | air | asphere |
| 8 | 18.825 | 0.549 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.09 | 0.035 | air | asphere |
| 10 | 94.262 | 0.23 | 1.639 / 23.5 | element 5, asphere |
| 11 | 3.073 | 0.313 | air | asphere |
| 12 | 0.802 | 0.58 | 1.535 / 55.7 | element 6, asphere |
| 13 | 0.805 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.303 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.092125 | -8.7015E-02 | 2.597E-01 | -2.1691E+00 | 6.3076E+00 | -7.7919E+00 | -2.0531E+00 | -2.827E-10 |
| 3 | -15.921 | -4.0316E-01 | -3.2446E+00 | 2.947E+01 | -1.5792E+02 | 4.8336E+02 | -7.8501E+02 | 5.2357E+02 |
| 4 | -4.4744 | -1.0543E-02 | -2.1262E+00 | 8.1507E+00 | -3.5238E+01 | 7.1704E+01 | -5.7444E+01 | 1.2688E-09 |
| 5 | 1.5429 | -4.1258E-01 | 1.1636E+00 | -5.5785E+00 | 3.3037E+00 | 1.2058E+01 | -1.7393E+01 | -2.512E-03 |
| 6 | -0.14326 | -1.1819E+00 | 9.9679E-01 | -2.8035E+00 | 1.0854E+01 | -1.3692E+01 | 3.7401E+00 | 1.2342E-03 |
| 7 | -6.6664 | 1.2402E-01 | -1.872E+00 | 4.107E+00 | -5.0651E+00 | 2.9061E+00 | 3.1001E-01 | -1.2377E+00 |
| 8 | -89.878 | 3.3552E-01 | -7.4483E-01 | 4.411E+00 | -1.9463E+01 | 4.1539E+01 | -4.4909E+01 | 1.925E+01 |
| 9 | 0.30568 | -2.1326E+00 | 8.5608E+00 | -2.2154E+01 | 4.1437E+01 | -5.2344E+01 | 3.8891E+01 | -1.2328E+01 |
| 10 | -49.922 | -3.3535E+00 | 1.131E+01 | -2.2974E+01 | 3.1368E+01 | -2.6956E+01 | 1.3555E+01 | -3.2976E+00 |
| 11 | -49.943 | -2.2011E+00 | 7.0466E+00 | -1.4676E+01 | 2.1058E+01 | -1.8113E+01 | 8.2118E+00 | -1.5083E+00 |
| 12 | -0.76485 | -1.4381E+00 | 1.6714E+00 | -1.6203E+00 | 1.1364E+00 | -5.0458E-01 | 1.241E-01 | -1.3007E-02 |
| 13 | -2.0303 | -5.3834E-01 | 5.6636E-01 | -4.0734E-01 | 1.8937E-01 | -5.4509E-02 | 8.7792E-03 | -6.0129E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.6 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 32.43 | mm | 0.259 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 18.95 | mm | 0.152 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.66 | mm | 0.117 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.49 | mm | 0.0279 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.98 | mm | 0.0398 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 5.87 | mm | 0.047 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
