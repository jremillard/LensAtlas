# Miniature camera lens, 4 elements, 3.43 mm, f/2.06

- lens: US9995908B2/embodiment-9
- source: US9995908B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.43
- f_number: 2.06
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 3.43 mm at f/2.06, with a half field of 39.3 degrees.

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
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.174 | air | stop |
| 2 | 1.512 | 0.578 | 1.544 / 55.9 | element 1, asphere |
| 3 | 8.202 | 0.034 | air | asphere |
| 4 | infinity | 0.339 | air |  |
| 5 | -1.497 | 0.379 | 1.671 / 19.5 | element 2, asphere |
| 6 | -2.333 | 0.049 | air | asphere |
| 7 | 1.793 | 0.288 | 1.544 / 55.9 | element 3, asphere |
| 8 | 2.495 | 0.77 | air | asphere |
| 9 | 1.275 | 0.483 | 1.544 / 55.9 | element 4, asphere |
| 10 | 1.019 | 0.5 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.494 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.5225 | 9.9771E-04 | 1.3661E-01 | -3.6046E-01 | 1.4226E-01 | 2.6074E-01 | -3.3025E-01 | 0 |
| 3 | 87.762 | -9.2092E-02 | -4.482E-01 | 1.9236E+00 | -5.8025E+00 | 7.978E+00 | -4.131E+00 | 0 |
| 5 | -23.853 | -5.8469E-01 | 1.0934E+00 | -2.0997E+00 | 3.1859E+00 | -1.926E+00 | 1.8371E-01 | 0 |
| 6 | -62.902 | -2.2E-01 | -2.6864E-01 | 1.8015E+00 | -3.1874E+00 | 3.0685E+00 | -1.1607E+00 | 0 |
| 7 | -0.97544 | -1.0476E-01 | 3.4464E-02 | -2.0679E-02 | 1.5455E-02 | -6.6262E-03 | 1.4066E-03 | -1.1754E-04 |
| 8 | -83.311 | 1.8939E-01 | -2.156E-01 | 1.3492E-01 | -4.991E-02 | 1.0726E-02 | -1.2378E-03 | 5.8247E-05 |
| 9 | -2.3223 | -3.1905E-01 | 1.8909E-01 | -1.1037E-01 | 4.9041E-02 | -1.2545E-02 | 1.6511E-03 | -8.7582E-05 |
| 10 | -2.6509 | -2.2906E-01 | 1.4703E-01 | -7.4341E-02 | 2.3913E-02 | -4.5978E-03 | 4.8556E-04 | -2.155E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.43 | mm | 0.0137 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.31 | mm | 0.0265 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.61 | mm | 0.0609 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.24 | mm | 0.0819 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -27.82 | mm | 0.223 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
