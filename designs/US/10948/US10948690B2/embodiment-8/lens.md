# Miniature camera lens, 5 elements, 8.49 mm, f/3

- lens: US10948690B2/embodiment-8
- source: US10948690B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.49
- f_number: 3
- half_field_deg: 16.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 8.49 mm at f/3, with a half field of 16.7 degrees.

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
- Half field: 16.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.498 | air | stop |
| 2 | 1.934 | 1.091 | 1.534 / 55.9 | element 1, asphere |
| 3 | -2.805 | 0.049 | air | asphere |
| 4 | -2.372 | 0.894 | 1.633 / 23.4 | element 2, asphere |
| 5 | -3.724 | 0.133 | air | asphere |
| 6 | -4.328 | 0.221 | 1.544 / 56 | element 3, asphere |
| 7 | 4.152 | 0.008 | air | asphere |
| 8 | infinity | 0.353 | air |  |
| 9 | -100 | 0.2 | 1.544 / 56 | element 4, asphere |
| 10 | 8.671 | 2.302 | air | asphere |
| 11 | -2.567 | 1.35 | 1.566 / 37.4 | element 5, asphere |
| 12 | -4.573 | 0.3 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.138 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.091897 | -4.1593E-03 | 2.8079E-03 | -9.0657E-03 | 7.8636E-03 | -3.977E-03 | 6.2903E-04 | 1.8569E-05 |
| 3 | -6.978 | 1.0928E-01 | -1.8699E-01 | 1.8472E-01 | -1.0438E-01 | 2.8456E-02 | -6.9792E-04 | -8.7423E-04 |
| 4 | -0.73841 | 1.8537E-01 | -2.3165E-01 | 2.2298E-01 | -1.2084E-01 | 2.5658E-02 | 5.3605E-03 | -2.6009E-03 |
| 5 | 6.9837 | 2.3961E-01 | -3.3407E-01 | 5.1527E-01 | -5.2518E-01 | 3.5662E-01 | -1.6181E-01 | 4.8158E-02 |
| 6 | 9.9577 | 1.0023E-01 | -2.4732E-01 | 6.0577E-01 | -7.6807E-01 | 4.9244E-01 | -1.2329E-01 | 1.1716E-02 |
| 7 | -90 | -6.1354E-02 | -1.5391E-01 | 5.8646E-01 | -1.1688E+00 | 1.1193E+00 | -5.1877E-01 | 9.6707E-02 |
| 9 | 90 | -1.81E-01 | 4.2849E-02 | -3.385E-01 | 7.1667E-01 | -1.2808E+00 | 1.1898E+00 | -3.9342E-01 |
| 10 | 30.094 | -4.9825E-02 | -1.5656E-02 | 3.562E-02 | -2.065E-01 | 3.7225E-01 | -2.4948E-01 | 6.1511E-02 |
| 11 | -3.3381 | -5.9898E-02 | 8.9068E-02 | -1.4183E-01 | 1.4425E-01 | -9.5053E-02 | 4.0235E-02 | -1.0597E-02 |
| 12 | -0.59619 | -1.3038E-01 | 1.5024E-01 | -1.2403E-01 | 6.6911E-02 | -2.3603E-02 | 5.3847E-03 | -7.6481E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 1.5827E-03 | -1.0168E-04 |
| 12 | 6.1355E-05 | -2.1129E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.49 | mm | 0.034 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.33 | mm | 0.0186 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.89 | mm | 0.111 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.86 | mm | 0.0309 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.66 | mm | 0.117 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -13.66 | mm | 0.109 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
