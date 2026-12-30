# Miniature camera lens, 4 elements, 3.91 mm, f/2.88

- lens: US8817386B2/embodiment-1
- source: US8817386B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.91
- f_number: 2.88
- half_field_deg: 35.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Image capturing lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 3.91 mm at f/2.88, with a half field
of 35.9 degrees.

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
- Half field: 35.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.22445 | 0.495 | 1.544 / 55.9 | element 1, asphere |
| 2 | -20.685 | 0.007 | air | asphere |
| 3 | infinity | 0.036 | air | stop |
| 4 | -11.2966 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | 3.3371 | 0.544 | air | asphere |
| 6 | -0.99569 | 0.423 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.91528 | 0.804 | air | asphere |
| 8 | -50 | 0.473 | 1.535 / 56.3 | element 4, asphere |
| 9 | 3.0376 | 0.6 | air | asphere |
| 10 | infinity | 0.2 | 1.516 / 64.1 |  |
| 11 | infinity | 0.428 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.82162 | 3.01987E-01 | -1.89694E-01 | -1.08638E-01 | 3.3361E-01 | -2.82679E-01 | -4.57314E-01 | 1.73626E-01 |
| 2 | 1 | -7.12175E-03 | 3.66098E-02 | -5.99575E-01 | 1.86575E+00 | -3.76555E+00 | 2.8306E+00 | -1.37294E-09 |
| 4 | 0 | 1.61443E-01 | -7.217E-02 | 6.83675E-01 | -2.70255E+00 | 5.5866E+00 | -4.36921E+00 | -7.14981E-04 |
| 5 | -10 | 2.58789E-01 | 2.09294E-02 | 4.05638E-01 | -5.81867E-01 | 1.63902E+00 | -8.57245E-01 | 1.23986E-04 |
| 6 | -0.372766 | -1.27306E-01 | -4.51498E-01 | 7.55067E-01 | 5.99779E-01 | -6.24047E-01 | 9.08742E-01 | -2.18203E-05 |
| 7 | -0.702416 | -5.43513E-02 | 4.02235E-02 | -4.30012E-01 | 8.66152E-01 | -1.48049E-01 | -4.986E-02 | -1.34079E-01 |
| 8 | 1 | -1.15041E-01 | 3.44071E-02 | 7.55486E-03 | -6.05383E-03 | 1.22439E-03 | -8.50716E-05 | 0 |
| 9 | -0.679071 | -1.57283E-01 | 6.40563E-02 | -2.42831E-02 | 6.33428E-03 | -9.29182E-04 | 5.69282E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.91 | mm | 0.0156 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The A16 row of the patent has six numbers for eight surfaces. They were given to the first six;
  with that the picture is sharp out to the edge.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
