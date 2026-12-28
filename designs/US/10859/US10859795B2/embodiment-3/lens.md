# Wide-angle lens, 6 elements, 1.333 mm, f/2

- lens: US10859795B2/embodiment-3
- source: US10859795B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.333
- f_number: 2
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by SINAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Lens assembly". It has 6
elements and 8 aspheric surfaces. The focal length is 1.333 mm at f/2, with a half field of 90
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.15 | 0.548 | 1.729 / 54.68 | element 1 |
| 2 | 2.994 | 1.944 | air |  |
| 3 | -6.087 | 1.04 | 1.531 / 55.839 | element 2, asphere |
| 4 | 1.768 | 0.805 | air | asphere |
| 5 | 4.128 | 1.467 | 1.714 / 29.666 | element 3 |
| 6 | -4.128 | 0.789 | air |  |
| 7 | infinity | 0.088 | air | stop |
| 8 | -18.799 | 0.843 | 1.531 / 55.839 | element 4, asphere |
| 9 | -1.79 | 0.112 | air | asphere |
| 10 | -1.592 | 0.492 | 1.661 / 20.373 | element 5, asphere |
| 11 | 8.153 | 0.11 | air | asphere |
| 12 | 2.182 | 1.767 | 1.531 / 55.839 | element 6, asphere |
| 13 | -2.098 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.17 |  |
| 15 | infinity | 0.1 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.17 |  |
| 17 | infinity | 2.388 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.9139E-04 | 2.2645E-05 | 0 | 0 | 0 | 0 |
| 4 | -0.8972752 | 5.787148E-03 | 1.585869E-03 | 0 | 0 | 0 | 0 |
| 8 | 105.4957 | -4.490435E-02 | -1.2592272E-02 | 1.5978017E-02 | -3.844068E-02 | 0 | 0 |
| 9 | 0.1289416 | -3.133156E-02 | -1.4734E-03 | -1.787063E-02 | 4.129583E-03 | 0 | 0 |
| 10 | -1.510921 | 4.1795136E-02 | -6.9707006E-02 | 3.004172E-03 | 7.601312E-03 | 0 | 0 |
| 11 | -519.4404 | -3.40789E-03 | 7.928762E-03 | -1.180959E-03 | -1.86297E-03 | 0 | 0 |
| 12 | -20.16761 | -1.12502E-03 | -1.007733E-02 | 2.5756216E-02 | -1.537442E-02 | 4.196863E-03 | -4.7823E-04 |
| 13 | 0 | 1.2505667E-02 | -2.067933E-03 | 6.025604E-03 | -3.42719E-03 | 1.391414E-03 | -1.8973E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.333 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- The printed 'half field of view 180°' is read as the full field of view.
