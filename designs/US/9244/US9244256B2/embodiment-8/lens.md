# Miniature camera lens, 5 elements, 3.6 mm, f/2.28

- lens: US9244256B2/embodiment-8
- source: US9244256B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.6
- f_number: 2.28
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length
is 3.6 mm at f/2.28, with a half field of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.073 | air | stop |
| 2 | 3.02 | 0.446 | 1.544 / 55.9 | element 1, asphere |
| 3 | -12.971 | 0.05 | air | asphere |
| 4 | 2.338 | 0.28 | 1.607 / 26.6 | element 2, asphere |
| 5 | 1.611 | 0.234 | air | asphere |
| 6 | 9.092 | 0.649 | 1.514 / 56.8 | element 3, asphere |
| 7 | -1.906 | 0.361 | air | asphere |
| 8 | -0.495 | 0.38 | 1.607 / 26.6 | element 4, asphere |
| 9 | -0.856 | 0.05 | air | asphere |
| 10 | 1.789 | 1.353 | 1.53 / 55.8 | element 5, asphere |
| 11 | 3.489 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.499 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 3.7752 | -3.9971E-02 | 3.1579E-02 | -4.0484E-01 | 9.4789E-01 | -1.3896E+00 | 1.0455E+00 | -3.4628E-01 |
| 3 | 89.874 | -6.9702E-02 | 4.4651E-02 | -2.6298E-01 | 2.9367E-01 | -2.3966E-01 | 1.5965E-01 | -7.2472E-02 |
| 4 | -44.319 | 1.8852E-01 | -8.4392E-01 | 2.0441E+00 | -3.6208E+00 | 3.9376E+00 | -2.3389E+00 | 5.5296E-01 |
| 5 | -4.7662 | -1.0709E-01 | 4.853E-02 | -4.8564E-02 | -2.0101E-01 | 3.3678E-01 | -2.6026E-01 | 7.9718E-02 |
| 6 | 57.007 | -1.2956E-01 | 1.0575E-01 | -5.7918E-01 | 1.1772E+00 | -1.4203E+00 | 9.0584E-01 | -2.2033E-01 |
| 7 | -8.0599 | -2.0817E-01 | 1.1482E-01 | -2.8066E-01 | 3.1418E-01 | -1.2652E-01 | -5.0863E-02 | 4.6179E-02 |
| 8 | -2.024 | 9.7552E-02 | -6.7077E-01 | 1.2111E+00 | -1.2206E+00 | 7.4976E-01 | -3.0622E-01 | 7.1923E-02 |
| 9 | -1.4115 | 4.1936E-01 | -7.7023E-01 | 8.2426E-01 | -4.4949E-01 | 7.9936E-02 | 2.755E-02 | -9.6533E-03 |
| 10 | -1.8667 | -1.3203E-01 | -3.8464E-03 | 5.2906E-02 | -4.497E-02 | 1.7574E-02 | -3.2232E-03 | 2.2545E-04 |
| 11 | -90 | 6.8448E-02 | -7.5635E-02 | 3.7149E-02 | -1.1296E-02 | 2.0501E-03 | -2.0208E-04 | 8.3112E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.55 | mm | 0.0364 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10 | mm | 0.08 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.13 | mm | 0.025 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.22 | mm | 0.0258 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.43 | mm | 0.0434 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
