# Miniature camera lens, 3 elements, 2.06 mm, f/2.65

- lens: US8786964B2/embodiment-8
- source: US8786964B2
- example: Embodiment 8, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.06
- f_number: 2.65
- half_field_deg: 33.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing lens assembly".
It has 3 elements and 6 aspheric surfaces. The focal length is 2.06 mm at f/2.65, with a half field
of 33.4 degrees.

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
- Half field: 33.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.071 | air | stop |
| 2 | 0.73 | 0.352 | 1.542 / 62.9 | element 1, asphere |
| 3 | 3.299 | 0.092 | air | asphere |
| 4 | -10.877 | 0.2 | 1.65 / 21.4 | element 2, asphere |
| 5 | infinity | 0.369 | air | asphere |
| 6 | -26.455 | 0.72 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.035 | 0.2 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 |  |
| 9 | infinity | 0.202 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.44223 | -1.4804E-01 | 1.4145E+00 | -1.2323E+01 | 2.8868E+01 | -1.2268E+02 | 0 | 0 |
| 3 | -26.268 | -8.898E-01 | -5.9142E+00 | 3.5046E+01 | -5.6498E+01 | -1.8618E+02 | 0 | 0 |
| 4 | 10.11 | -1.5531E+00 | 4.1683E+00 | -1.5265E+01 | 2.6562E+02 | -8.8822E+02 | 0 | 0 |
| 5 | -1 | -5.2522E-01 | 3.2099E+00 | 8.1121E+00 | 6.4975E+01 | -1.4815E+02 | 0 | 0 |
| 6 | -1 | -1.086E+00 | -3.0205E+00 | 2.1885E+01 | -9.2143E+01 | 1.9158E+02 | -4.5509E+02 | 6.4847E+02 |
| 7 | -4.9918 | -4.123E-01 | 1.981E-01 | -1.5163E-01 | 2.5241E-02 | -4.9244E-02 | 3.2158E-02 | -4.6092E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.06 | mm | 0.00824 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
