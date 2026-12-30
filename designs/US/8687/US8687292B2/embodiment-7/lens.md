# Miniature camera lens, 6 elements, 3.68 mm, f/2.5

- lens: US8687292B2/embodiment-7
- source: US8687292B2
- example: Embodiment 7, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.68
- f_number: 2.5
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image system lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.68 mm at f/2.5, with a half field
of 37.4 degrees.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.993 | 0.241 | 1.64 / 23.3 | element 1, asphere |
| 2 | 1.33 | 0.184 | air | asphere |
| 3 | infinity | -0.139 | air | stop |
| 4 | 1.366 | 0.453 | 1.544 / 55.9 | element 2, asphere |
| 5 | -15.18 | 0.427 | air | asphere |
| 6 | -5.603 | 0.294 | 1.544 / 55.9 | element 3, asphere |
| 7 | -6.912 | 0.203 | air | asphere |
| 8 | -1.079 | 0.25 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.834 | 0.039 | air | asphere |
| 10 | 1.577 | 0.33 | 1.544 / 55.9 | element 5, asphere |
| 11 | 4.294 | 0.411 | air | asphere |
| 12 | 2.705 | 0.962 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.652 | 0.45 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.495 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.066551 | -1.3004E-01 | 2.5655E-01 | -4.6812E-01 | 3.4374E-01 | -1.2206E-01 | 0 | 0 |
| 2 | -6.5559 | -1.2983E-01 | 8.7976E-01 | -1.8486E+00 | 1.7928E+00 | -7.1223E-01 | 0 | 0 |
| 4 | -5.0994 | -1.6839E-01 | 8.5828E-01 | -1.6121E+00 | 1.4785E+00 | -4.03E-01 | 0 | 0 |
| 5 | -17.565 | -1.1775E-01 | -2.0722E-02 | 1.0966E-01 | -8.2521E-02 | -1.3566E-01 | 4.7317E-01 | 0 |
| 6 | 1.4593 | -2.9291E-01 | -6.2942E-03 | -3.7395E-02 | 1.7631E-01 | 1.9933E-01 | -2.4101E-01 | 0 |
| 7 | 3 | -3.4015E-01 | -2.5717E-02 | -2.8111E-03 | 2.4774E-01 | -1.1011E-01 | -3.2864E-02 | 0 |
| 8 | -3.6708 | -3.3483E-01 | 1.0301E-01 | 4.9124E-01 | -6.8986E-01 | 5.3815E-01 | -1.7648E-01 | 0 |
| 9 | -0.070259 | -2.7649E-01 | 3.0532E-01 | 4.3277E-03 | -1.1447E-01 | 5.5969E-02 | 9.7684E-03 | 0 |
| 10 | -8.1393 | 7.8826E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3767E-03 | 0 |
| 11 | 3 | 1.7557E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -19.725 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -2.996 | -1.8222E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.68 | mm | 0.0147 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
