# Wide-angle lens, 5 elements, 2.54 mm, f/2.72

- lens: US9435985B2/embodiment-7
- source: US9435985B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.54
- f_number: 2.72
- half_field_deg: 49.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 2.54 mm at f/2.72, with a half field of 49.1 degrees.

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
- Half field: 49.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.691 | 0.4 | 1.645 / 22.5 | element 1, asphere |
| 2 | 1.262 | 0.655 | air | asphere |
| 3 | infinity | 0.04 | air | stop |
| 4 | 4.268 | 0.561 | 1.535 / 55.7 | element 2, asphere |
| 5 | -1.942 | 0.355 | air | asphere |
| 6 | -2.531 | 0.258 | 1.645 / 22.5 | element 3, asphere |
| 7 | 9.769 | 0.061 | air | asphere |
| 8 | -8.662 | 1.049 | 1.535 / 55.7 | element 4, asphere |
| 9 | -0.78 | 0.284 | air | asphere |
| 10 | 1.028 | 0.3 | 1.53 / 55.8 | element 5, asphere |
| 11 | 0.519 | 0.65 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.511 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.72743 | 7.0325E-02 | -1.4392E-01 | 4.7306E-01 | -7.3525E-01 | 5.8819E-01 | -1.9058E-01 | 0 |
| 2 | -10.592 | 7.0377E-01 | -8.5584E-01 | 1.7077E+00 | -2.4752E+00 | 3.374E+00 | -2.5319E+00 | 0 |
| 4 | -51.246 | -7.1577E-02 | -6.1543E-02 | -1.8389E+00 | 3.258E+00 | -6.9553E+00 | 0 | 0 |
| 5 | 5.1342 | -2.6364E-01 | 3.8404E-01 | -2.3238E+00 | 4.8876E+00 | -4.5879E+00 | 0 | 0 |
| 6 | -6.078 | -6.452E-01 | 1.896E-01 | 6.4492E-02 | 2.2792E-01 | -3.8081E-02 | 0 | 0 |
| 7 | -90 | -3.6163E-01 | 6.8334E-02 | 3.399E-01 | -3.2355E-01 | 9.3255E-02 | 0 | 0 |
| 8 | -90 | 1.335E-02 | -4.2883E-01 | 9.2455E-01 | -1.0501E+00 | 7.2307E-01 | -2.9634E-01 | 5.576E-02 |
| 9 | -2.0953 | -7.8551E-02 | 5.2635E-02 | -3.3743E-02 | 2.9426E-03 | 1.7409E-02 | -5.6241E-03 | 0 |
| 10 | -16.391 | -1.8401E-02 | -2.0312E-02 | 8.8543E-03 | -1.091E-03 | -4.004E-05 | 1.9963E-05 | -1.2791E-06 |
| 11 | -3.9902 | -6.3178E-02 | 1.793E-02 | -4.2918E-03 | 6.1881E-04 | -4.3853E-05 | 1.2943E-06 | -1.3879E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.54 | mm | 0.0102 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -12.14 | mm | 0.0971 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.58 | mm | 0.0206 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.09 | mm | 0.0247 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.53 | mm | 0.0122 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.49 | mm | 0.0199 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
