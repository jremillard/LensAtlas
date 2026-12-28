# Miniature camera lens, 4 elements, 3.71 mm, f/2.8

- lens: US8411377B2/table-10
- source: US8411377B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.71
- f_number: 2.8
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for image
photographing". It has 4 elements and 8 aspheric surfaces. The focal length is 3.71 mm at f/2.8,
with a half field of 36.8 degrees.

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
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.062 | air | stop |
| 2 | 2.35228 | 0.394 | 1.53 / 55.8 | element 1, asphere |
| 3 | 2.98779 | 0.122 | air | asphere |
| 4 | 1.55085 | 0.307 | 1.53 / 55.8 | element 2, asphere |
| 5 | 1.79538 | 0.679 | air | asphere |
| 6 | -4.4467 | 0.904 | 1.53 / 55.8 | element 3, asphere |
| 7 | -1.22594 | 0.07 | air | asphere |
| 8 | 1.67046 | 0.427 | 1.65 / 21.4 | element 4, asphere |
| 9 | 0.98244 | 1 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.914 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.71301 | -1.74178E-02 | 1.03426E-01 | 2.48839E-02 | -5.94096E-01 | 6.99307E-01 | 4.97245E-01 | -7.36173E-01 |
| 3 | -1 | -4.42725E-01 | 5.77351E-01 | -3.11675E-01 | -5.07007E-01 | 4.70876E-01 | 4.22237E-01 | -6.38966E-02 |
| 4 | -1 | -6.14573E-01 | 7.91905E-02 | 4.22834E-01 | -3.01918E-01 | -5.02189E-01 | 6.13552E-02 | 8.54527E-01 |
| 5 | -1 | -2.64122E-01 | -1.7589E-01 | 4.08447E-01 | -2.0414E-01 | 7.63956E-02 | -2.54666E-01 | 1.89305E-01 |
| 6 | -175.618 | -9.05403E-02 | 1.97882E-01 | -3.64373E-01 | 2.34801E-01 | -5.21143E-02 | -6.40847E-03 | 4.50485E-03 |
| 7 | -0.727874 | 4.27081E-02 | 4.01417E-02 | -1.46595E-01 | 9.29328E-02 | -1.21316E-03 | -2.5893E-02 | 9.08845E-03 |
| 8 | -13.4957 | -1.12312E-01 | -4.59464E-02 | 6.67763E-03 | 2.31878E-03 | 3.8544E-04 | 2.50585E-04 | -4.26252E-05 |
| 9 | -4.7301 | -1.43307E-01 | 3.43014E-02 | -7.29121E-03 | 1.04921E-03 | -1.16891E-05 | -3.60619E-05 | 9.55771E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.71 | mm | 0.0148 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 17.18 | mm | 0.137 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 14.97 | mm | 0.12 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.91 | mm | 0.0233 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.86 | mm | 0.0389 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
