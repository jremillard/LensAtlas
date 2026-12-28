# Wide-angle lens, 5 elements, 2.75 mm, f/2.23

- lens: US11668898B2/embodiment-8
- source: US11668898B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.75
- f_number: 2.23
- half_field_deg: 49.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 2.75 mm at f/2.23, with a half field of 49.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.272 | air |  |
| 2 | infinity | 0.012 | air | stop |
| 3 | 2.36 | 0.453 | 1.545 / 56.1 | element 1, asphere |
| 4 | 94.801 | -0.032 | air | asphere |
| 5 | infinity | 0.236 | air |  |
| 6 | -17.005 | 0.607 | 1.545 / 56.1 | element 2, asphere |
| 7 | -1.918 | -0.361 | air | asphere |
| 8 | infinity | 0.623 | air |  |
| 9 | -0.613 | 0.23 | 1.669 / 19.5 | element 3, asphere |
| 10 | -1.165 | 0.03 | air | asphere |
| 11 | 1.955 | 0.58 | 1.566 / 37.4 | element 4, asphere |
| 12 | -4.637 | 0.194 | air | asphere |
| 13 | 1.189 | 0.415 | 1.534 / 55.9 | element 5, asphere |
| 14 | 0.76 | 0.7 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.232 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1.1951 | -7.6165E-02 | -4.4534E-02 | -1.574E-01 | -1.395E-01 | 0 | 0 | 0 |
| 4 | 90 | -2.1772E-01 | -2.3898E-01 | 4.3545E-02 | -3.0046E-02 | 0 | 0 | 0 |
| 6 | -90 | -2.6718E-01 | 2.4791E-02 | -1.1928E+00 | 1.8074E+00 | 2.5273E-01 | -1.6575E+00 | 0 |
| 7 | 0.15252 | -1.1097E-01 | -3.1424E-01 | 1.6404E-01 | 1.3474E-01 | 9.1245E-01 | -1.9968E+00 | 9.5976E-01 |
| 9 | -0.93741 | 7.2753E-01 | -1.6979E+00 | 1.2034E+00 | 4.09E+00 | -8.4489E+00 | 4.3882E+00 | 1.1497E+00 |
| 10 | -0.99042 | 3.1039E-01 | -1.2827E+00 | 2.4634E+00 | -2.492E+00 | 1.7835E+00 | -1.2499E+00 | 6.9664E-01 |
| 11 | -0.25083 | -2.0149E-03 | -3.3811E-01 | 6.903E-01 | -9.9119E-01 | 9.2158E-01 | -5.3978E-01 | 1.9068E-01 |
| 12 | -57.504 | 3.4441E-01 | -3.2602E-01 | 7.5301E-02 | 5.5572E-02 | -5.1663E-02 | 1.8919E-02 | -3.5532E-03 |
| 13 | -1.0258 | -3.3919E-01 | -1.1789E-01 | 4.747E-01 | -5.2828E-01 | 3.0706E-01 | -1.0132E-01 | 1.9165E-02 |
| 14 | -2.0127 | -3.7149E-01 | 3.2803E-01 | -2.0946E-01 | 9.1233E-02 | -2.6841E-02 | 5.2428E-03 | -6.502E-04 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | -1.1345E+00 | 0 |
| 10 | -1.6664E-01 | 0 |
| 11 | -3.7041E-02 | 3.04E-03 |
| 12 | 3.1941E-04 | -9.7787E-06 |
| 13 | -1.9427E-03 | 8.2023E-05 |
| 14 | 4.616E-05 | -1.4205E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.75 | mm | 0.011 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.43 | mm | 0.0354 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.91 | mm | 0.0313 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.32 | mm | 0.0186 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.51 | mm | 0.0201 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.94 | mm | 0.0475 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
