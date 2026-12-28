# Miniature camera lens, 4 elements, 6.62 mm, f/2.2

- lens: US10295799B2/example-8
- source: US10295799B2
- example: Example 8, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.62
- f_number: 2.2
- half_field_deg: 25.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NANCHANG O-FILM OPTICAL-ELECTRONIC TECH CO., LTD. from the patent
"Imaging lens and imaging apparatus". It has 4 elements and 6 aspheric surfaces. The focal length is
6.62 mm at f/2.2, with a half field of 25.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.0654 | 2.6 | 1.90366 / 31.31 | element 1 |
| 2 | 6.2582 | 0.4 | air |  |
| 3 | -12.2276 | 0.6 | 1.6336 / 23.61 | element 2, asphere |
| 4 | 9.195 | 0.3 | air | asphere |
| 5 | infinity | 0.3501 | air | stop |
| 6 | -4.0654 | 0.9845 | 1.53114 / 55.44 | element 3, asphere |
| 7 | -3.5571 | 0.1 | air | asphere |
| 8 | 2.7802 | 0.9845 | 1.53114 / 55.44 | element 4, asphere |
| 9 | 11.1674 | 0.1 | air | asphere |
| 10 | infinity | 1 | 1.5168 / 64.2 |  |
| 11 | infinity | 2.4693 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 17.69507 | 2.2741981E-03 | 1.3529127E-03 | 1.8968717E-03 | -2.9727994E-04 | -8.6087094E-05 | -1.1924552E-05 | -2.4545183E-04 |
| 4 | -13.309709 | -6.073951E-03 | 2.8882853E-02 | 1.2903369E-02 | -1.0837399E-01 | 1.1880894E-01 | -4.1956537E-02 | -3.4619014E-04 |
| 6 | -1 | 2.7944412E-04 | 2.6649555E-02 | -1.1730467E-01 | 1.2670214E-01 | -8.0899654E-02 | 6.9096025E-03 | 1.185847E-02 |
| 7 | -1 | -9.3820316E-02 | -2.2743719E-03 | 2.3640115E-02 | 1.6481327E-02 | -1.5502266E-02 | 1.2035957E-03 | -1.0314368E-03 |
| 8 | -0.79385583 | -1.1513875E-01 | 8.5393628E-03 | 3.850654E-02 | -1.9012334E-02 | 1.7151986E-03 | 1.9548192E-04 | 4.3998188E-05 |
| 9 | -5765.4549 | 7.1483837E-02 | -1.0210789E-01 | 3.5879472E-02 | -3.1610068E-03 | -9.6044759E-04 | -7.902546E-05 | 2.317664E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -1.2475186E-04 | -5.8858964E-05 | -2.0926703E-05 | -3.5933835E-06 | 5.0988972E-05 | -1.4833389E-04 | -5.7885137E-05 |
| 4 | -2.3879855E-04 | -2.0440682E-04 | 2.2490158E-03 | -8.496248E-04 | -2.7804347E-03 | -2.8516694E-04 | 1.7883701E-03 |
| 6 | 1.1111771E-02 | 9.1430215E-03 | -3.4822305E-03 | -2.8821784E-02 | 2.1090802E-02 | -7.8381542E-03 | 2.2478976E-03 |
| 7 | -1.05044E-04 | 1.3028418E-04 | 2.1193123E-04 | 2.4545238E-04 | 1.8375402E-04 | -1.9195203E-04 | 1.5472907E-04 |
| 8 | 2.5406699E-05 | 1.0324973E-05 | 4.5544663E-07 | 2.1869788E-07 | 5.9124367E-08 | 2.2318569E-08 | 2.5422997E-06 |
| 9 | 1.6839075E-05 | 8.057436E-06 | 7.0133348E-07 | -1.0654495E-07 | -2.3286726E-07 | -1.7763933E-07 | -1.9584231E-06 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 9.5788164E-05 | 3.3245981E-05 | -1.714632E-05 | 4.553858E-06 |
| 4 | -1.7968101E-04 | -3.5277748E-05 | -4.7909828E-05 | 3.2995507E-05 |
| 6 | -4.4269909E-04 | 9.6828077E-04 | 4.4083575E-04 | -4.1828232E-04 |
| 7 | -8.2418037E-05 | 1.3299131E-05 | 4.585026E-06 | -8.3941673E-06 |
| 8 | 4.1053268E-07 | 3.0189538E-07 | -8.1565031E-07 | 1.5374776E-07 |
| 9 | 7.8007801E-09 | 5.4483969E-07 | 4.0231023E-07 | -1.7281335E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.62 | mm | 0.0265 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
