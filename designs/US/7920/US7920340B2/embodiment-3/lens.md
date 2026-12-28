# Miniature camera lens, 4 elements, 5.93 mm, f/2.85

- lens: US7920340B2/embodiment-3
- source: US7920340B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.93
- f_number: 2.85
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens system for
taking image". It has 4 elements and 8 aspheric surfaces. The focal length is 5.93 mm at f/2.85,
with a half field of 32.5 degrees.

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
- Half field: 32.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.27 | air | stop |
| 2 | 2.02347 | 0.868 | 1.544 / 55.9 | element 1, asphere |
| 3 | -25.33201 | 0.1 | air | asphere |
| 4 | 86.63811 | 0.356 | 1.632 / 23.4 | element 2, asphere |
| 5 | 3.64925 | 1.131 | air | asphere |
| 6 | -2.28859 | 1.378 | 1.53 / 55.8 | element 3, asphere |
| 7 | -1.45512 | 0.42 | air | asphere |
| 8 | 3.77664 | 0.497 | 1.53 / 55.8 | element 4, asphere |
| 9 | 1.53862 | 0.78 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 1.123 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.193392 | 2.30707E-03 | -4.88276E-03 | 4.72661E-03 | -4.67879E-03 | 0 | 0 | 0 |
| 3 | -555.828 | -8.75677E-03 | -1.25516E-02 | 3.05794E-03 | -3.91258E-03 | 0 | 0 | 0 |
| 4 | 5485.78 | 1.28975E-02 | -1.27453E-02 | 5.8142E-03 | -1.85302E-03 | 0 | 0 | 0 |
| 5 | 2.86059 | 2.54139E-02 | 4.5441E-03 | -1.24823E-03 | 4.56754E-03 | 0 | 0 | 0 |
| 6 | -1.44728 | -4.40306E-02 | -5.20584E-03 | -5.75901E-03 | 3.20694E-04 | 8.50683E-04 | 5.60588E-04 | -5.85888E-04 |
| 7 | -0.781986 | 2.84899E-02 | -7.80416E-03 | 2.47181E-04 | 1.38281E-04 | 4.70225E-05 | 2.9095E-06 | -3.3677E-06 |
| 8 | -55.8153 | -2.1064E-02 | 3.39559E-03 | -1.31038E-04 | -1.2913E-05 | 1.13744E-07 | 1.15668E-07 | -5.89772E-09 |
| 9 | -7.05109 | -2.34757E-02 | 3.01728E-03 | -2.73458E-04 | 9.48294E-06 | 2.81994E-07 | -3.07557E-08 | -4.28521E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.93 | mm | 0.0237 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.48 | mm | 0.0278 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.04 | mm | 0.0483 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.79 | mm | 0.0383 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.31 | mm | 0.0425 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
