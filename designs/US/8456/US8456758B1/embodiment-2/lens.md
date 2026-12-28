# Miniature camera lens, 5 elements, 3.53 mm, f/2.46

- lens: US8456758B1/embodiment-2
- source: US8456758B1
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.53
- f_number: 2.46
- half_field_deg: 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.53 mm at f/2.46, with a half field
of 38.6 degrees.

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
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.079 | air | stop |
| 2 | 2.17341 | 0.488 | 1.535 / 56.3 | element 1, asphere |
| 3 | -8.2645 | 0.144 | air | asphere |
| 4 | -49.7659 | 0.24 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.0859 | 0.222 | air | asphere |
| 6 | 10.9425 | 0.567 | 1.535 / 56.3 | element 3, asphere |
| 7 | -2.87618 | 0.281 | air | asphere |
| 8 | -0.80183 | 0.29 | 1.535 / 56.3 | element 4, asphere |
| 9 | -1.21252 | 0.22 | air | asphere |
| 10 | 0.93578 | 0.682 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.8746 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.571 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.66123 | -2.73318E-02 | -2.45328E-02 | -1.26022E-01 | 1.37152E-01 | -1.80996E-01 | -2.10085E-02 | 0 |
| 3 | 14.3813 | -1.42297E-01 | 7.134E-02 | -1.38075E-01 | 9.40797E-03 | -2.63369E-02 | 6.91512E-03 | 0 |
| 4 | 20 | -2.43416E-01 | 4.56479E-01 | -4.42867E-01 | 1.4991E-01 | 2.18251E-02 | 1.65083E-03 | 0 |
| 5 | -21.5151 | -1.37105E-01 | 3.17429E-01 | -2.98057E-01 | 1.05315E-01 | 1.53085E-02 | -3.67513E-02 | 0 |
| 6 | 35.1112 | -9.69559E-02 | -8.81104E-02 | 1.39598E-01 | 2.91333E-02 | -2.78326E-01 | 3.43775E-01 | -1.61568E-01 |
| 7 | -50 | -2.34781E-02 | -1.61659E-01 | 1.33306E-01 | -3.97206E-02 | -5.13183E-03 | -1.68104E-03 | 0 |
| 8 | -6.13574 | 7.40164E-02 | -4.47148E-01 | 4.44522E-01 | -1.51419E-01 | 1.47426E-02 | -8.35964E-03 | 1.91229E-04 |
| 9 | -0.470796 | 1.19198E-01 | -1.33369E-01 | 4.67754E-02 | 6.23436E-02 | -6.84953E-03 | -2.00804E-02 | 6.07389E-03 |
| 10 | -5.29221 | -1.57147E-01 | 5.23109E-02 | -1.26638E-02 | 1.64198E-03 | 5.11461E-04 | -1.83918E-04 | 1.46899E-05 |
| 11 | -3.79578 | -8.19015E-02 | 2.9587E-02 | -8.17949E-03 | 1.53418E-03 | -1.74879E-04 | 9.22891E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.53 | mm | 0.0141 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.27 | mm | 0.0262 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.58 | mm | 0.0366 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.32 | mm | 0.0346 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.87 | mm | 0.047 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.68 | mm | 0.0694 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
