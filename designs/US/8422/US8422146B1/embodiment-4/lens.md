# Miniature camera lens, 4 elements, 2.81 mm, f/2.7

- lens: US8422146B1/embodiment-4
- source: US8422146B1
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.81
- f_number: 2.7
- half_field_deg: 35.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Imaging lens assembly". It has
4 elements and 8 aspheric surfaces. The focal length is 2.81 mm at f/2.7, with a half field of 35.2
degrees.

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
- Half field: 35.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.41887 | 0.399 | 1.544 / 55.9 | element 1, asphere |
| 2 | 26.512 | 0.035 | air | asphere |
| 3 | infinity | 0.301 | air | stop |
| 4 | -5.3501 | 0.23 | 1.607 / 26.6 | element 2, asphere |
| 5 | 9.5238 | 0.2 | air | asphere |
| 6 | -2.53098 | 0.896 | 1.534 / 55.1 | element 3, asphere |
| 7 | -0.61367 | 0.099 | air | asphere |
| 8 | -40.8163 | 0.415 | 1.534 / 55.1 | element 4, asphere |
| 9 | 0.77953 | 0.6 | air | asphere |
| 10 | infinity | 0.2 | 1.517 / 64.2 |  |
| 11 | infinity | 0.433 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -11.5591 | 4.8508E-01 | -9.93869E-01 | 1.82099E+00 | -2.91118E+00 | 2.03504E+00 | -1.32674E+00 |
| 2 | 0.00000000000234394 | -4.06348E-02 | -2.85251E-01 | 6.89055E-02 | 2.35979E+00 | -2.01508E+01 | 3.80088E+01 |
| 4 | 0.0000000000000067424 | -1.34833E-01 | 3.55726E-01 | -8.75937E+00 | 4.10638E+01 | -1.00158E+02 | 9.98312E+01 |
| 5 | -30 | 1.96603E-01 | -6.2139E-01 | 2.11604E+00 | -7.54443E+00 | 1.36027E+01 | -9.19609E+00 |
| 6 | 7.67658 | 1.42341E-01 | 5.42665E-01 | -1.62682E+00 | 5.05435E+00 | -7.72734E+00 | 4.53823E+00 |
| 7 | -3.80986 | -4.96734E-01 | 1.00693E+00 | -1.46397E+00 | 1.30892E+00 | -2.99454E-01 | -9.2404E-02 |
| 8 | -30 | -1.13259E-01 | 2.15181E-02 | 4.19367E-02 | -2.50837E-02 | 5.65376E-03 | -5.5116E-04 |
| 9 | -7.4724 | -1.54606E-01 | 8.81597E-02 | -4.07696E-02 | 1.01077E-02 | -1.04382E-03 | -1.23202E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.81 | mm | 0.0112 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.74 | mm | 0.0219 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.61 | mm | 0.0449 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.31 | mm | 0.0105 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.43 | mm | 0.0114 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
