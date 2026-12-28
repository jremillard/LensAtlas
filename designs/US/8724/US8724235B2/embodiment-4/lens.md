# Miniature camera lens, 3 elements, 1.83 mm, f/2.46

- lens: US8724235B2/embodiment-4
- source: US8724235B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.83
- f_number: 2.46
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Photographing lens system". It
has 3 elements and 6 aspheric surfaces. The focal length is 1.83 mm at f/2.46, with a half field of
37.4 degrees.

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
| 1 | 1.28982 | 0.421 | 1.544 / 55.9 | element 1, asphere |
| 2 | -1.67197 | -0.049 | air | asphere |
| 3 | infinity | 0.367 | air | stop |
| 4 | -0.3968 | 0.259 | 1.64 / 23.3 | element 2, asphere |
| 5 | -0.5471 | 0.108 | air | asphere |
| 6 | 1.41272 | 0.504 | 1.544 / 55.9 | element 3, asphere |
| 7 | 1.19259 | 0.2 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 |  |
| 9 | infinity | 0.1 | air |  |
| 10 | infinity | 0.4 | 1.517 / 64.2 |  |
| 11 | infinity | 0.08 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -11.359 | 1.71493E-01 | -2.61175E+00 | 1.06364E+00 | -1.47306E+01 | -3.64178E+01 | -9.78218E-01 | -2.02281E+01 |
| 2 | 0 | -9.43861E-01 | 1.74774E-01 | -8.86854E+00 | 4.21379E+01 | -3.67035E-03 | -1.34782E-02 | -1.09463E-02 |
| 4 | -2.42717 | -2.28375E+00 | 9.93835E+00 | 7.16172E+01 | -3.61008E+02 | 2.28085E+02 | -3.37781E-03 | -7.18286E-02 |
| 5 | -1.03607 | -4.77662E-02 | 3.60066E+00 | 1.50025E+01 | 1.06548E+01 | -2.19178E+02 | 2.16101E+02 | 1.07613E+02 |
| 6 | -31.8145 | -3.34696E-01 | 7.65864E-01 | -8.25858E-01 | 3.65729E-01 | 4.37134E-03 | -4.30298E-02 | 6.04847E-03 |
| 7 | -14.536 | -3.4455E-01 | 3.18359E-01 | -2.40529E-01 | 1.10758E-01 | -3.39721E-02 | -5.6797E-03 | 4.48138E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.83 | mm | 0.00732 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.41 | mm | 0.0113 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.89 | mm | 0.0551 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -72.81 | mm | 0.582 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
