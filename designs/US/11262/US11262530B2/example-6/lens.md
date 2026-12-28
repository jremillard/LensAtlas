# Camera lens, 4 elements, 12 mm, f/2.8

- lens: US11262530B2/example-6
- source: US11262530B2
- example: Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12
- f_number: 2.8
- half_field_deg: 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens composed of five
optical elements". It has 4 elements and 10 aspheric surfaces. The focal length is 12 mm at f/2.8,
with a half field of 12.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 2.6101 | 1.309 | 1.553 / 71.68 | element 1, asphere |
| 3 | 21.689 | 0.2171 | air | asphere |
| 4 | infinity | -0.1741 | air | stop |
| 5 | 11.0124 | 0.3 | 1.661 / 20.37 | element 2, asphere |
| 6 | 5.0186 | 1.7098 | air | asphere |
| 7 | -13.0628 | 0.3 | 1.535 / 55.66 | element 3, asphere |
| 8 | 7.2164 | 0.7491 | air | asphere |
| 9 | infinity | 0.4116 | 1.661 / 20.37 | asphere |
| 10 | infinity | 0.05 | air | asphere |
| 11 | 10.8284 | 0.3 | 1.535 / 55.66 | element 4, asphere |
| 12 | 13.1968 | 0.5 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 4.258 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.924316E-04 | -1.684336E-04 | -5.793915E-05 | -2.45347E-06 | 0 | 0 | 0 |
| 3 | 0 | -1.147623E-03 | 1.461546E-03 | -1.322531E-04 | -1.703886E-05 | -8.996783E-08 | -2.6149E-08 | 0 |
| 5 | 0 | -1.905004E-02 | 1.736622E-02 | -5.3495E-03 | 9.817E-04 | -9.245059E-05 | 0 | 0 |
| 6 | -6.08 | -1.756461E-02 | 2.976244E-02 | -1.749609E-02 | 8.391846E-03 | -2.773491E-03 | 5.313835E-04 | -4.593963E-05 |
| 7 | 0 | -6.738738E-02 | 4.100722E-02 | 8.067919E-02 | -1.399091E-01 | 9.078331E-02 | -2.749752E-02 | 3.187747E-03 |
| 8 | 0 | -1.095502E-01 | 1.631097E-01 | -9.332872E-02 | 1.638625E-02 | 5.871895E-03 | -1.844373E-03 | 0 |
| 9 | 0 | -8.571128E-02 | 7.132122E-02 | -1.477621E-03 | -5.887492E-02 | 3.197182E-02 | -5.106155E-03 | 1.356969E-04 |
| 10 | 0 | -3.135403E-01 | 5.43148E-01 | -4.90797E-01 | 2.262353E-01 | -5.351967E-02 | 5.329476E-03 | -2.083138E-05 |
| 11 | 0 | -3.907639E-01 | 6.41287E-01 | -6.255188E-01 | 3.673216E-01 | -1.256184E-01 | 2.301281E-02 | -1.741061E-03 |
| 12 | -9 | -8.21222E-02 | 5.44033E-02 | -4.64521E-02 | 3.891956E-02 | -1.81573E-02 | 4.086032E-03 | -3.517601E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 12.5 deg | 2.62 | mm | 0.0524 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 2.71148): ih 2.62 is the same nominal sensor value in every
  example; the printed data at ω 12.5 give 2.71 (distortion).
