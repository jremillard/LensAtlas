# Miniature camera lens, 6 elements, 2.58 mm, f/1.95

- lens: US9541732B2/example-4
- source: US9541732B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.58
- f_number: 1.95
- half_field_deg: 41.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
2.58 mm at f/1.95, with a half field of 41.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0301 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1818 | 0.348 | 1.544 / 55.9 | element 1, asphere |
| 2 | 98.0343 | 0.0602 | air | asphere |
| 3 | infinity | 0.0608 | air | stop |
| 4 | 50.511 | 0.1747 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.3991 | 0.1435 | air | asphere |
| 6 | 6.9719 | 0.4517 | 1.544 / 55.9 | element 3, asphere |
| 7 | -10.5191 | 0.0673 | air | asphere |
| 8 | 55.2724 | 0.1706 | 1.65 / 21.4 | element 4, asphere |
| 9 | -87.9191 | 0.2149 | air | asphere |
| 10 | 98.3353 | 0.4888 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.9324 | 0.1879 | air | asphere |
| 12 | -1.4418 | 0.229 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.2381 | 0.25 | air | asphere |
| 14 | infinity | 0.25 | 1.517 / 64.2 |  |
| 15 | infinity | 0.1764 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.56111597 | 2.6379569E-02 | 6.097983E-02 | -1.5410195E-01 | 2.7225848E-01 | -3.40305E-01 | 0 | 0 |
| 2 | -43307.249 | 5.5496179E-02 | -8.8806192E-02 | 1.8679677E-01 | -3.6880101E-01 | 2.3517579E-01 | 0 | 0 |
| 4 | 3569.2809 | 1.0702759E-01 | 9.2658044E-02 | -1.7866221E-01 | 4.7580326E-02 | 4.249119E-01 | 0 | 0 |
| 5 | -0.76850564 | 1.1073321E-01 | 2.7080351E-01 | 1.9368353E-01 | -1.856254E+00 | 4.8748126E+00 | 0 | 0 |
| 6 | 110.25335 | -1.2975498E-01 | -2.206794E-01 | 4.168115E-01 | -6.7656556E-01 | -5.3836411E-01 | 0 | 0 |
| 7 | 187.99436 | -2.2969899E-01 | -2.1742967E-01 | 1.0003602E-01 | -6.6756683E-01 | -1.0556445E-01 | 0 | 0 |
| 8 | 4783.3143 | -4.285641E-01 | -3.4818677E-01 | 2.6518763E-01 | 7.4954774E-02 | -1.2932578E+00 | 0 | 0 |
| 9 | -2535.8872 | -3.8588068E-01 | -1.4544375E-01 | 8.2583863E-02 | 1.1991825E-01 | -2.7344438E-01 | 0 | 0 |
| 10 | -217590.65 | -1.3079882E-01 | -2.6089557E-01 | 1.6180474E+00 | -5.4320361E+00 | 9.0637358E+00 | -7.6905609E+00 | 2.0333774E+00 |
| 11 | -5.2643704 | -1.6277204E-01 | 2.0559726E-02 | 5.9633918E-01 | -6.0047519E-01 | -1.6672172E-01 | 3.6324345E-01 | -1.0480118E-01 |
| 12 | -2.6686129 | -5.6765843E-01 | 7.5064032E-01 | -7.085244E-01 | 2.5097469E-01 | 5.4455113E-02 | 7.724108E-02 | -8.050361E-02 |
| 13 | -13.702007 | -2.9319915E-01 | 3.6435032E-01 | -3.1687894E-01 | 1.6974499E-01 | -6.235293E-02 | 1.4844654E-02 | -1.6331469E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.58 | mm | 0.0103 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.59 | mm | 0.006 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
