# Miniature camera lens, 5 elements, 3.88 mm, f/2.7

- lens: US8537472B2/embodiment-12
- source: US8537472B2
- example: Embodiment 12, TABLE-US-00033 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.88
- f_number: 2.7
- half_field_deg: 34.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.88 mm at f/2.7, with a
half field of 34.6 degrees.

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
- Half field: 34.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.65008 | 0.4 | 1.544 / 55.9 | element 1, asphere |
| 2 | -22.2222 | -0.004 | air | asphere |
| 3 | infinity | 0.667 | air | stop |
| 4 | -19.305 | 0.26 | 1.64 / 23.3 | element 2, asphere |
| 5 | 5.011 | 0.15 | air | asphere |
| 6 | -20 | 0.269 | 1.64 / 23.3 | element 3, asphere |
| 7 | -9.4431 | 0.15 | air | asphere |
| 8 | -13.7019 | 1.14 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.80076 | 0.214 | air | asphere |
| 10 | -66.6667 | 0.3 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.83367 | 0.8 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.64 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.575809 | -3.8629E-02 | 2.49839E-02 | -2.74567E-01 | 5.89494E-01 | -7.30697E-01 | 3.2687E-01 |
| 2 | -1 | -5.98181E-02 | 1.24559E-01 | -1.1138E+00 | 3.53848E+00 | -5.55477E+00 | 3.3556E+00 |
| 4 | -1 | -2.20433E-01 | 2.96919E-02 | -5.72422E-02 | 5.41614E-02 | -2.54531E-01 | 2.39603E-01 |
| 5 | -1 | -1.97835E-01 | -3.23899E-02 | -3.95239E-02 | -1.58817E-02 | 4.29394E-02 | -6.0102E-03 |
| 6 | -20 | 1.14002E-02 | -5.7408E-02 | -5.94963E-02 | 4.54997E-02 | 3.25239E-02 | -2.52444E-02 |
| 7 | -19.4907 | 3.21781E-02 | 2.03967E-02 | -9.98589E-03 | 2.89254E-03 | -5.71422E-03 | 1.74513E-03 |
| 8 | -1 | 1.21598E-02 | 2.88603E-02 | -2.30374E-02 | 1.42312E-02 | -5.17292E-03 | 8.17459E-04 |
| 9 | -3.85911 | -7.26893E-02 | 3.53462E-02 | -1.6337E-02 | 6.03977E-03 | 4.89769E-04 | -2.25337E-04 |
| 10 | -1 | -3.68484E-02 | -6.09985E-02 | 3.66928E-02 | -8.34201E-03 | 2.11031E-04 | 7.64864E-05 |
| 11 | -5.82545 | -7.53556E-02 | 1.52077E-02 | -2.58292E-03 | 2.26288E-04 | -2.93619E-05 | 2.61728E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.88 | mm | 0.0155 | printed | TABLE-US-00033 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.38 | mm | 0.035 | printed | TABLE-US-00033 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.19 | mm | 0.0495 | printed | TABLE-US-00033 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 27.69 | mm | 0.222 | printed | TABLE-US-00033 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.52 | mm | 0.0122 | printed | TABLE-US-00033 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.51 | mm | 0.0121 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
