# Miniature camera lens, 8 elements, 9.54 mm, f/2

- lens: US11314050B2/embodiment-3
- source: US11314050B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.54
- f_number: 2
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical system,
image capturing unit and electronic device". It has 8 elements and 16 aspheric surfaces. The focal
length is 9.54 mm at f/2, with a half field of 40 degrees.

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
| 1 | infinity | -0.689 | air | stop |
| 2 | 4.425 | 0.932 | 1.545 / 56.1 | element 1, asphere |
| 3 | 9.25 | 0.103 | air | asphere |
| 4 | 4.628 | 0.316 | 1.66 / 20.4 | element 2, asphere |
| 5 | 4.562 | 0.767 | air | asphere |
| 6 | 13.308 | 0.353 | 1.686 / 18.4 | element 3, asphere |
| 7 | 10.301 | 0.473 | air | asphere |
| 8 | -37.267 | 0.3 | 1.686 / 18.4 | element 4, asphere |
| 9 | -113.361 | 0.02 | air | asphere |
| 10 | 33.431 | 1.18 | 1.522 / 62.2 | element 5, asphere |
| 11 | -14.926 | 0.921 | air | asphere |
| 12 | -4.409 | 0.5 | 1.686 / 18.4 | element 6, asphere |
| 13 | -4.4 | -0.281 | air | asphere |
| 14 | infinity | 0.301 | air |  |
| 15 | 3.262 | 0.683 | 1.562 / 44.6 | element 7, asphere |
| 16 | 3.976 | 2.711 | air | asphere |
| 17 | 15.486 | 0.6 | 1.582 / 30.2 | element 8, asphere |
| 18 | 4.005 | 1 | air | asphere |
| 19 | infinity | 0.17 | 1.517 / 64.2 |  |
| 20 | infinity | 0.458 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.2367 | 1.744E-03 | 4.4393E-05 | 2.5039E-05 | -1.6161E-05 | 4.7207E-06 | -6.9892E-07 | 4.4634E-08 |
| 3 | -16.065 | -1.5332E-02 | 6.4677E-03 | -1.9054E-03 | 3.9134E-04 | -5.0477E-05 | 3.6088E-06 | -9.9422E-08 |
| 4 | -0.9246 | -1.8156E-02 | 4.5492E-03 | -9.9599E-04 | 1.674E-04 | -1.5303E-05 | 5.664E-07 | 8.4122E-09 |
| 5 | 0.31206 | -5.2127E-03 | -9.7079E-04 | 5.5239E-04 | -1.7321E-04 | 3.2272E-05 | -3.3755E-06 | 1.4404E-07 |
| 6 | -45.855 | -5.4129E-03 | -7.5981E-04 | 3.0438E-05 | -6.6168E-05 | 2.0557E-05 | -2.3067E-06 | 9.5954E-08 |
| 7 | 1.5211 | -8.418E-03 | -8.6287E-04 | 3.3014E-04 | -1.849E-04 | 5.2671E-05 | -5.9524E-06 | 2.3942E-07 |
| 8 | 30.68 | -1.5592E-03 | -5.4576E-03 | 2.5428E-03 | -7.6838E-04 | 1.5602E-04 | -1.8866E-05 | 1.1895E-06 |
| 9 | 90 | 1.5834E-02 | -1.8156E-02 | 7.4926E-03 | -1.7592E-03 | 2.4631E-04 | -1.9917E-05 | 8.0428E-07 |
| 10 | -99 | 1.9309E-02 | -1.7157E-02 | 7.0032E-03 | -1.6547E-03 | 2.3182E-04 | -1.8441E-05 | 6.6755E-07 |
| 11 | 5.4086 | -6.4954E-03 | 2.9081E-03 | -1.2264E-03 | 2.6099E-04 | -2.7716E-05 | 5.7284E-07 | 1.8475E-07 |
| 12 | -0.79118 | 1.2804E-02 | 6.6261E-04 | -1.1605E-03 | 3.5409E-04 | -6.2401E-05 | 7.1689E-06 | -5.184E-07 |
| 13 | -1.2475 | 2.9456E-03 | 2.2626E-03 | -1.113E-03 | 2.7912E-04 | -4.3803E-05 | 4.4773E-06 | -2.8144E-07 |
| 15 | -1.12 | -9.6758E-03 | 8.446E-04 | -4.2216E-04 | 1.1298E-04 | -1.8414E-05 | 1.8669E-06 | -1.1556E-07 |
| 16 | -1.3169 | 2.0007E-03 | -2.2602E-03 | 3.7777E-04 | -4.1739E-05 | 3.1912E-06 | -1.6495E-07 | 5.439E-09 |
| 17 | 1.758 | -2.5336E-02 | 3.2655E-03 | -3.3965E-04 | 2.6851E-05 | -1.4296E-06 | 4.8282E-08 | -9.8613E-10 |
| 18 | -1.0917 | -2.6457E-02 | 3.5164E-03 | -3.7128E-04 | 2.7761E-05 | -1.4134E-06 | 4.735E-08 | -9.9034E-10 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -3.0498E-08 | 0 |
| 9 | -1.0224E-08 | 0 |
| 10 | 2.669E-09 | -6.3507E-10 |
| 11 | -1.8792E-08 | 5.7839E-10 |
| 12 | 2.1138E-08 | -3.7013E-10 |
| 13 | 9.6832E-09 | -1.384E-10 |
| 15 | 3.9714E-09 | -5.748E-11 |
| 16 | -1.0229E-10 | 8.295E-13 |
| 17 | 1.1104E-11 | -5.2956E-14 |
| 18 | 1.165E-11 | -5.8565E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.54 | mm | 0.0382 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 14.57 | mm | 0.117 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 540.04 | mm | 4.32 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -69.8 | mm | 0.558 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -81.05 | mm | 0.648 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 19.92 | mm | 0.159 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 133.28 | mm | 1.07 | printed | TABLE-US-00006 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 24.05 | mm | 0.192 | printed | TABLE-US-00006 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -9.46 | mm | 0.0757 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
