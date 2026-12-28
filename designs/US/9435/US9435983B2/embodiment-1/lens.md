# Miniature camera lens, 6 elements, 3.43 mm, f/1.49

- lens: US9435983B2/embodiment-1
- source: US9435983B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.43
- f_number: 1.49
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.43 mm at f/1.49, with a half field of 39.5 degrees.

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
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.379 | air | stop |
| 2 | 1.971 | 0.608 | 1.544 / 55.9 | element 1, asphere |
| 3 | 20.123 | 0.072 | air | asphere |
| 4 | 2.175 | 0.22 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.453 | 0.33 | air | asphere |
| 6 | 5.257 | 0.605 | 1.544 / 55.9 | element 3, asphere |
| 7 | -6.297 | 0.235 | air | asphere |
| 8 | -1.849 | 0.369 | 1.639 / 23.5 | element 4, asphere |
| 9 | -3.921 | 0.035 | air | asphere |
| 10 | 2.764 | 0.767 | 1.544 / 55.9 | element 5, asphere |
| 11 | 11.071 | 0.084 | air | asphere |
| 12 | 1.38 | 0.515 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.038 | 0.5 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.211 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.14122 | 6.0019E-03 | -2.0455E-02 | 5.2521E-02 | -6.5019E-02 | 4.4922E-02 | -1.2911E-02 | 0 |
| 3 | 56.571 | -1.399E-01 | 3.8146E-01 | -5.0071E-01 | 3.7508E-01 | -1.555E-01 | 2.6323E-02 | 0 |
| 4 | -20.854 | -1.5961E-01 | 3.9683E-01 | -5.2655E-01 | 3.7709E-01 | -1.5573E-01 | 2.934E-02 | 0 |
| 5 | -10.711 | 1.0006E-01 | -2.3491E-01 | 4.8993E-01 | -5.7385E-01 | 3.2447E-01 | -6.7935E-02 | 0 |
| 6 | -27.135 | -2.1102E-02 | -2.0765E-02 | 2.484E-02 | -5.0577E-02 | 3.1913E-02 | -3.2508E-03 | 0 |
| 7 | 19.46 | -1.0022E-01 | 1.0466E-01 | -1.1443E-01 | -1.1064E-01 | 3.1028E-01 | -2.0637E-01 | 4.4824E-02 |
| 8 | 0.059832 | -4.2234E-02 | 2.5525E-01 | -4.1883E-01 | 4.0121E-01 | -1.7178E-01 | 2.4733E-02 | 0 |
| 9 | -1.6319 | -1.7273E-01 | 2.7202E-01 | -2.9855E-01 | 2.1903E-01 | -8.0629E-02 | 1.1357E-02 | 0 |
| 10 | -4.1407 | -6.2428E-02 | 4.2657E-02 | -7.7588E-02 | 5.0411E-02 | -1.8616E-02 | 2.9934E-03 | 0 |
| 11 | -84.42 | 6.6726E-03 | 7.6962E-03 | -2.6784E-02 | 1.1361E-02 | -1.7195E-03 | 8.0226E-05 | 0 |
| 12 | -1.991 | -3.8651E-01 | 1.8957E-01 | -5.8319E-02 | 1.3599E-02 | -2.2647E-03 | 2.304E-04 | -1.0791E-05 |
| 13 | -2.024 | -2.7404E-01 | 1.6911E-01 | -7.5249E-02 | 2.2681E-02 | -4.1865E-03 | 4.1525E-04 | -1.6809E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.43 | mm | 0.0137 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.97 | mm | 0.0318 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.78 | mm | 0.0622 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.36 | mm | 0.0429 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.88 | mm | 0.047 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.56 | mm | 0.0525 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -16.31 | mm | 0.13 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
