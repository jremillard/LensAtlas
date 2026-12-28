# Miniature camera lens, 5 elements, 4.26 mm, f/2.2

- lens: US9874720B2/embodiment-2
- source: US9874720B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.26
- f_number: 2.2
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system, image
capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 4.26 mm at f/2.2, with a half field of 36.7 degrees.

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
- Half field: 36.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.355 | air | stop |
| 2 | 1.433 | 0.598 | 1.514 / 56.8 | element 1, asphere |
| 3 | 13.186 | 0.049 | air | asphere |
| 4 | 14.07 | 0.23 | 1.645 / 22.5 | element 2, asphere |
| 5 | 3.301 | 0.418 | air | asphere |
| 6 | -29.974 | 0.31 | 1.645 / 22.5 | element 3, asphere |
| 7 | 184.09 | 0.455 | air | asphere |
| 8 | 2.592 | 0.358 | 1.583 / 30.2 | element 4, asphere |
| 9 | 2.539 | 0.482 | air | asphere |
| 10 | 1.857 | 0.813 | 1.514 / 56.8 | element 5, asphere |
| 11 | 1.458 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.502 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.2975 | 1.2862E-01 | 3.9649E-02 | -2.015E-01 | 2.9272E-01 | -1.5467E-01 | 3.7769E-04 | -6.3564E-05 |
| 3 | 81.912 | -1.9618E-01 | 4.0625E-01 | -3.3533E-01 | 5.6801E-02 | 5.4258E-03 | 4.439E-03 | -3.9417E-04 |
| 4 | 87.117 | -2.5172E-01 | 6.9076E-01 | -8.0504E-01 | 5.8341E-01 | -3.8992E-01 | 2.539E-01 | -6.9494E-02 |
| 5 | -22.073 | -3.2237E-02 | 4.4486E-01 | -1.2562E+00 | 3.3213E+00 | -5.6475E+00 | 5.1544E+00 | -1.8174E+00 |
| 6 | 84.244 | -2.2106E-01 | 1.7191E-01 | -7.4596E-01 | 2.2556E+00 | -3.8055E+00 | 3.3412E+00 | -1.1189E+00 |
| 7 | -90 | -2.3927E-01 | 2.7268E-01 | -7.2621E-01 | 1.3911E+00 | -1.5388E+00 | 9.2822E-01 | -2.1942E-01 |
| 8 | -60.541 | 7.4805E-02 | -1.9078E-01 | 1.7742E-01 | -1.5111E-01 | 8.7045E-02 | -2.8469E-02 | 3.9818E-03 |
| 9 | -71.121 | -1.502E-02 | 2.8248E-02 | -6.3923E-02 | 4.4907E-02 | -1.5386E-02 | 2.6362E-03 | -1.8365E-04 |
| 10 | -18.799 | -1.1421E-01 | 1.184E-02 | 1.2119E-02 | -4.427E-03 | 5.661E-04 | -1.9588E-05 | -8.2651E-07 |
| 11 | -7.5324 | -5.3886E-02 | 1.1688E-02 | -3.324E-03 | 8.1285E-04 | -1.3714E-04 | 1.2803E-05 | -4.6805E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.26 | mm | 0.017 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.08 | mm | 0.0246 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.75 | mm | 0.054 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -39.96 | mm | 0.32 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 142.22 | mm | 1.14 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -42.57 | mm | 0.341 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
