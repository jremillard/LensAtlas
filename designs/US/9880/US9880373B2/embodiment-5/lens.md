# Miniature camera lens, 5 elements, 6.29 mm, f/2.82

- lens: US9880373B2/embodiment-5
- source: US9880373B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.29
- f_number: 2.82
- half_field_deg: 25.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 6.29 mm at f/2.82, with a half field of 25.1 degrees.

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
- Half field: 25.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.52 | air | stop |
| 2 | 1.41 | 0.836 | 1.515 / 56.5 | element 1, asphere |
| 3 | -52.23 | 0.232 | air | asphere |
| 4 | -4.39 | 0.294 | 1.639 / 23.5 | element 2, asphere |
| 5 | 8.233 | 0.189 | air | asphere |
| 6 | 5.937 | 0.32 | 1.639 / 23.5 | element 3, asphere |
| 7 | 4.288 | 1.497 | air | asphere |
| 8 | -3.471 | 0.32 | 1.544 / 56 | element 4, asphere |
| 9 | 6.04 | 0.151 | air | asphere |
| 10 | 6.246 | 0.925 | 1.639 / 23.5 | element 5, asphere |
| 11 | 239.051 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.316 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.3073 | 5.8181E-02 | 1.5749E-02 | -2.2002E-02 | 3.1914E-02 | -1.5084E-02 | 0 | 0 |
| 3 | -41.469 | 7.1849E-02 | -1.2563E-01 | 1.4774E-01 | -1.2165E-01 | 4.2911E-02 | 0 | 0 |
| 4 | -89.586 | 3.1579E-02 | -2.59E-01 | 5.9136E-01 | -7.4219E-01 | 5.4171E-01 | -1.6756E-01 | 0 |
| 5 | -89.917 | 5.5627E-02 | -5.9135E-01 | 1.0812E+00 | -1.0069E+00 | 5.0507E-01 | -1.5249E-01 | 0 |
| 6 | -88.785 | -4.3733E-02 | -2.0587E-01 | -7.0561E-01 | 2.6084E+00 | -3.245E+00 | 1.2714E+00 | 0 |
| 7 | -1.0004 | 6.9505E-02 | -2.5666E-02 | -2.0565E-01 | 6.9643E-01 | -7.2301E-01 | 2.4963E-01 | 0 |
| 8 | -28.039 | -5.157E-02 | 1.0335E-02 | 1.5471E-04 | 1.5352E-03 | -7.3319E-04 | 1.1659E-04 | -6.4457E-06 |
| 9 | -89.107 | 4.0472E-02 | -4.0767E-02 | 1.6932E-02 | -4.7526E-03 | 8.5464E-04 | -8.614E-05 | 3.6181E-06 |
| 10 | -1.0193 | -5.3868E-02 | 4.6222E-02 | -2.6356E-02 | 6.9186E-03 | -8.8172E-04 | 5.2346E-05 | -1.1464E-06 |
| 11 | -87.813 | -5.8748E-02 | 1.4231E-02 | 1.6336E-03 | -2.8505E-03 | 7.5282E-04 | -7.6213E-05 | 2.6731E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.29 | mm | 0.0252 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.68 | mm | 0.0214 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.44 | mm | 0.0355 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -26.16 | mm | 0.209 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 10.03 | mm | 0.0802 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
