# Miniature camera lens, 6 elements, 4.136 mm, f/2.2

- lens: US10712535B2/embodiment-1
- source: US10712535B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.136
- f_number: 2.2
- half_field_deg: 43.11
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC OPTICS SOLUTIONS PTE. LTD. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.136 mm at f/2.2, with a half field of
43.11 degrees.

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
- Half field: 43.11 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16 | air | stop in the patent, stop |
| 2 | 2.089 | 0.429 | 1.5163 / 64.14 | 1 in the patent, element 1, asphere |
| 3 | 11.438 | 0.04 | air | 2 in the patent, asphere |
| 4 | 4.067 | 0.25 | 1.8081 / 22.76 | 3 in the patent, element 2, asphere |
| 5 | 3.316 | 0.37 | air | 4 in the patent, asphere |
| 6 | -3.909 | 0.23 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -11.963 | 0.073 | air | 6 in the patent, asphere |
| 8 | 5.989 | 0.531 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -14.47 | 0.67 | air | 8 in the patent, asphere |
| 10 | 10.836 | 0.62 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.218 | 0.851 | air | 10 in the patent, asphere |
| 12 | -1.542 | 0.31 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 6.764 | 0.139 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.06427 | 1.2132E-02 | 1.1934E-02 | -1.0758E-02 | 1.6482E-02 | -3.9866E-03 | -5.4048E-04 | 3.2981E-03 |
| 3 | -41.245 | 1.017E-02 | -3.7867E-03 | 2.0505E-02 | 6.4367E-03 | -3.4677E-03 | 2.9634E-03 | 3.6551E-03 |
| 4 | -12.807 | -2.5383E-02 | -1.4178E-02 | 1.4452E-02 | 1.3277E-02 | 2.2021E-03 | -2.7806E-03 | -3.6353E-03 |
| 5 | -1.2209 | -6.4986E-02 | -1.1067E-02 | -3.7181E-03 | 1.1728E-03 | 7.1279E-03 | 5.321E-03 | -8.4249E-03 |
| 6 | 10.106 | -2.2024E-02 | -4.2429E-03 | -2.2381E-02 | 3.0529E-03 | -2.2021E-04 | -2.3386E-03 | 8.0841E-03 |
| 7 | 66.219 | -3.584E-02 | 4.3772E-02 | 1.7455E-02 | -1.8656E-02 | 1.4991E-03 | -3.1869E-03 | 2.6377E-03 |
| 8 | -1.1837 | -9.9828E-02 | 5.2989E-02 | -2.435E-03 | -2.7613E-03 | -1.6608E-04 | -2.0199E-04 | 3.1148E-04 |
| 9 | 37.02 | -7.1583E-02 | -5.8178E-03 | -1.4947E-03 | 3.3874E-03 | -3.985E-04 | 1.6265E-04 | 2.8184E-04 |
| 10 | 17.625 | -2.3192E-02 | 2.8125E-03 | -3.4814E-03 | 2.1779E-04 | 1.6643E-06 | 6.0894E-06 | 5.986E-07 |
| 11 | -0.33957 | 3.22E-02 | 4.9458E-03 | -1.9474E-03 | 2.7145E-04 | -1.581E-06 | -3.0521E-07 | -2.435E-07 |
| 12 | -2.8119 | -4.098E-02 | 8.1668E-03 | 1.7255E-04 | -6.4327E-05 | -6.7E-06 | 1.2015E-06 | -4.7425E-08 |
| 13 | 3.6108 | -2.849E-02 | 3.0479E-03 | -2.7082E-04 | 6.516E-06 | -4.3401E-06 | 8.2532E-07 | -4.5183E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.136 | mm | 0.0165 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.11 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
