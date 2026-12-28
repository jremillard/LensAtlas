# Wide-angle lens, 5 elements, 2.13 mm, f/2.12

- lens: US9335514B2/embodiment-8
- source: US9335514B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.13
- f_number: 2.12
- half_field_deg: 45.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length
is 2.13 mm at f/2.12, with a half field of 45.7 degrees.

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
- Half field: 45.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.152 | 0.747 | 1.53 / 55.8 | element 1, asphere |
| 2 | 2.653 | 0.853 | air | asphere |
| 3 | infinity | 0.024 | air | stop |
| 4 | 12.209 | 0.812 | 1.542 / 62.9 | element 2, asphere |
| 5 | -1.358 | 0.113 | air | asphere |
| 6 | infinity | 0.373 | 1.633 / 23.4 | element 3, asphere |
| 7 | 2.673 | 0.094 | air | asphere |
| 8 | 22.759 | 1.379 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.059 | 0.056 | air | asphere |
| 10 | 1.848 | 0.523 | 1.65 / 21.4 | element 5, asphere |
| 11 | 0.852 | 0.747 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.443 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -90 | 9.6515E-02 | -3.3057E-02 | 1.1219E-02 | 1.7447E-03 | -2.9113E-03 | 1.0459E-03 | -1.281E-04 |
| 2 | -3.4864 | 2.0794E-01 | 2.7384E-01 | -1.4005E+00 | 4.0737E+00 | -6.2754E+00 | 5.1712E+00 | -1.7361E+00 |
| 4 | -78.691 | -9.571E-02 | 2.7733E-01 | -4.432E+00 | 2.4131E+01 | -7.5455E+01 | 1.2286E+02 | -8.5793E+01 |
| 5 | -6.1698 | -4.254E-01 | 8.3331E-01 | -3.8509E+00 | 1.1032E+01 | -1.8843E+01 | 1.7175E+01 | -6.6273E+00 |
| 6 | 0 | -2.0893E-01 | 3.2545E-01 | -1.5008E+00 | 3.6232E+00 | -4.8014E+00 | 3.3791E+00 | -9.9242E-01 |
| 7 | 0.59085 | -9.9844E-02 | -8.3294E-02 | 9.4541E-02 | -1.2817E-02 | -1.1131E-02 | 2.4957E-03 | -5.8039E-04 |
| 8 | -78.266 | 7.9604E-02 | -1.6983E-01 | 6.5276E-02 | 1.6085E-01 | -1.8826E-01 | 7.8561E-02 | -1.1954E-02 |
| 9 | -5.4012 | -3.2046E-01 | 4.5017E-01 | -4.7585E-01 | 3.1417E-01 | -1.1008E-01 | 1.6329E-02 | -1.3265E-04 |
| 10 | -6.1078 | -1.7205E-01 | 7.8709E-02 | -6.0236E-02 | 3.6974E-02 | -1.023E-02 | -5.2082E-05 | 3.2718E-04 |
| 11 | -3.4586 | -1.3659E-01 | 6.8729E-02 | -3.0326E-02 | 1.1202E-02 | -2.9506E-03 | 4.426E-04 | -2.7624E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.13 | mm | 0.00852 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.47 | mm | 0.0438 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.3 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.22 | mm | 0.0338 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.9 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.07 | mm | 0.0246 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
