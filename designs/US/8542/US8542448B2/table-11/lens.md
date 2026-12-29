# Miniature camera lens, 5 elements, 3.64 mm, f/2.2

- lens: US8542448B2/table-11
- source: US8542448B2
- example: Table 11, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.64
- f_number: 2.2
- half_field_deg: 37.36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens, imaging apparatus and
portable terminal device". It has 5 elements and 10 aspheric surfaces. The focal length is 3.64 mm
at f/2.2.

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
- Half field: 37.36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.09 | air | stop |
| 2 | 2.2332 | 0.5734 | 1.53339 / 55.9 | element 1, asphere |
| 3 | -7.6772 | 0.1 | air | asphere |
| 4 | 6.907 | 0.4 | 1.63351 / 23.6 | element 2, asphere |
| 5 | 2.0027 | 0.3353 | air | asphere |
| 6 | 3.6082 | 0.5503 | 1.53339 / 55.9 | element 3, asphere |
| 7 | 6.4731 | 0.4503 | air | asphere |
| 8 | -7.3699 | 0.788 | 1.53339 / 55.9 | element 4, asphere |
| 9 | -1.0668 | 0.1 | air | asphere |
| 10 | 1.6806 | 0.4141 | 1.53339 / 55.9 | element 5, asphere |
| 11 | 0.6217 | 0.6 | air | asphere |
| 12 | infinity | 0.145 | 1.51633 / 64.1 |  |
| 13 | infinity | 0.4207 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.7225467 | -2.2871883E-02 | 1.4991957E-01 | -7.1526603E-01 | 9.7269252E-01 | 4.5967845E-01 | -3.0311879E+00 | 3.2859603E+00 |
| 3 | 0 | 3.8634354E-02 | -4.5296378E-01 | 1.1430204E+00 | -1.9147638E+00 | 2.615166E+00 | -2.800895E+00 | 1.7539036E+00 |
| 4 | 0 | 4.4405676E-02 | -5.2454281E-01 | 1.19751E+00 | -2.0644832E+00 | 3.6136654E+00 | -4.4623276E+00 | 2.8859846E+00 |
| 5 | 0.39148721 | 4.0924355E-02 | -4.2549258E-01 | 6.7101148E-01 | -6.2879148E-01 | 7.4649891E-01 | -8.4683039E-01 | 4.9949302E-01 |
| 6 | -14.865722 | -1.5914585E-02 | 3.7287612E-02 | -4.1391882E-01 | 4.6825801E-01 | 4.2658976E-01 | -1.2737952E+00 | 9.8860518E-01 |
| 7 | -225.00109 | -2.1022896E-02 | 2.2642402E-01 | -5.909911E-01 | 3.5594436E-01 | 3.1331946E-01 | -5.5465639E-01 | 2.8013754E-01 |
| 8 | 16.560866 | -6.1653033E-02 | 4.0367083E-01 | -7.1702502E-01 | 3.9129737E-01 | 1.0391569E-01 | -2.6262516E-01 | 1.5675555E-01 |
| 9 | -10.228922 | -3.4078359E-01 | 2.783961E-01 | -3.2616948E-02 | -1.1374494E-01 | -1.0576123E-02 | 7.2748733E-02 | -1.724825E-02 |
| 10 | -6.2728982 | -2.1420953E-01 | -8.5896798E-02 | 1.0474134E-01 | -1.899612E-02 | 1.1241371E-02 | -1.131697E-02 | 3.7457747E-03 |
| 11 | -4.0054792 | 2.5883967E-02 | -2.9884739E-01 | 2.6577511E-01 | -4.639746E-02 | -6.5310045E-02 | 4.5990149E-02 | -1.2108874E-02 |

| surface | A10 |
|---|---|
| 2 | -1.2141624E+00 |
| 3 | -4.6449968E-01 |
| 4 | -7.217692E-01 |
| 5 | -1.0837182E-01 |
| 6 | -2.6666781E-01 |
| 7 | -4.8072028E-02 |
| 8 | -3.8502743E-02 |
| 9 | -2.3624352E-03 |
| 10 | -4.1159358E-04 |
| 11 | 1.188371E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.64 | mm | 0.0146 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.31 | mm | 0.0265 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.6 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.33 | mm | 0.115 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.24 | mm | 0.0179 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
