# Miniature camera lens, 4 elements, 3.34 mm, f/2.86

- lens: US8405755B2/embodiment-6
- source: US8405755B2
- example: Embodiment 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.34
- f_number: 2.86
- half_field_deg: 34.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 3.34 mm at f/2.86, with a
half field of 34.7 degrees.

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
- Half field: 34.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.065 | air | stop |
| 2 | 1.68712 | 0.418 | 1.543 / 56.5 | element 1, asphere |
| 3 | -19.97055 | 0.579 | air | asphere |
| 4 | -0.91082 | 0.315 | 1.634 / 23.8 | element 2, asphere |
| 5 | -2.02641 | 0.2 | air | asphere |
| 6 | 3.39504 | 0.51 | 1.53 / 55.8 | element 3, asphere |
| 7 | -10.8064 | 0.285 | air | asphere |
| 8 | 1.1357 | 0.579 | 1.53 / 55.8 | element 4, asphere |
| 9 | 1.04151 | 0.6 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.09 | air |  |
| 12 | infinity | 0.5 | 1.517 / 64.2 |  |
| 13 | infinity | 0.127 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.39268 | -3.27156E-02 | -2.49289E-01 | 1.24939E+00 | -5.52896E+00 | 5.79063E+00 | 5.84683E+00 | -1.30278E+01 |
| 3 | 504.75 | -1.75829E-01 | -1.08063E-01 | -3.61736E-01 | 1.97487E-01 | -1.07211E+00 | 3.09656E+00 | -3.16889E+00 |
| 4 | -4.38817 | -8.46393E-01 | 2.06259E+00 | -3.75142E+00 | 5.73359E+00 | -6.16974E+00 | 5.14746E+00 | -2.2757E+00 |
| 5 | 0.947141 | -2.42659E-01 | 9.24382E-01 | -1.37414E+00 | 1.83588E+00 | -1.47635E+00 | 6.1887E-01 | -8.81877E-02 |
| 6 | 4.79154 | -8.24446E-02 | 1.21822E-01 | -1.48694E-01 | 6.28248E-02 | 1.86824E-03 | -1.01496E-02 | 1.9407E-03 |
| 7 | 42.5211 | -5.46251E-03 | 5.03402E-02 | -4.71284E-02 | 9.08434E-03 | 2.34276E-03 | -7.07513E-04 | -9.60868E-05 |
| 8 | -1.73078 | -2.32876E-01 | 1.23689E-01 | -5.80937E-02 | 1.84037E-02 | -2.78402E-03 | 1.42408E-04 | 8.75044E-07 |
| 9 | -2.07179 | -1.71353E-01 | 7.57171E-02 | -2.45796E-02 | 3.10244E-03 | 6.76002E-04 | -2.46936E-04 | 2.30363E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.34 | mm | 0.0134 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.88 | mm | 0.023 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.93 | mm | 0.0234 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.94 | mm | 0.0395 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 21.01 | mm | 0.168 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
