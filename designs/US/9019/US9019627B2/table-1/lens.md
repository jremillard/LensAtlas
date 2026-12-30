# Miniature camera lens, 5 elements, 3.788 mm, f/2

- lens: US9019627B2/table-1
- source: US9019627B2
- example: Table 1, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.788
- f_number: 2
- half_field_deg: 36.73
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sintai Optical (Shenzhen) Co., Ltd. from the patent "Lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.788 mm at f/2, with a half field of
36.73 degrees.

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
- Half field: 36.725 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3145444 | air | stop |
| 2 | 1.576389 | 0.5060648 | 1.5441 / 56.0936 | element 1, asphere |
| 3 | -19.23017 | 0.08299641 | air | asphere |
| 4 | 5.684401 | 0.2 | 1.6355 / 23.8914 | element 2, asphere |
| 5 | 1.732757 | 0.5446903 | air | asphere |
| 6 | 61.64659 | 0.4338082 | 1.5441 / 56.0936 | element 3, asphere |
| 7 | -10.83543 | 0.5638359 | air | asphere |
| 8 | -9.246462 | 0.5977102 | 1.5441 / 56.0936 | element 4, asphere |
| 9 | -1.07823 | 0.3426267 | air | asphere |
| 10 | -2.98641 | 0.3 | 1.5441 / 56.0936 | element 5, asphere |
| 11 | 1.488291 | 0.22 | air | asphere |
| 12 | infinity | 0.2 | 1.5168 / 64.1673 |  |
| 13 | infinity | 0.60816269 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.08592385 | 8.28E-04 | 2.7814E-02 | -4.349E-02 | 4.2159E-02 | 2.7193E-02 | -5.462E-02 | 2.0833E-02 |
| 3 | 0 | 6.5159E-02 | -4.025E-02 | 4.5417E-02 | -2.977E-02 | -5.24E-03 | 0 | 0 |
| 4 | 0 | -3.236E-02 | 5.9999E-02 | -4.594E-02 | -2.42E-02 | 5.705E-03 | -3.35E-03 | 0 |
| 5 | -0.1483306 | -7.041E-02 | 1.34261E-01 | -6.603E-02 | -1.376E-02 | 4.1003E-02 | -1.415E-02 | 1.0503E-02 |
| 6 | 0 | -8.603E-02 | 4.121E-03 | -3.01E-03 | -9.28E-03 | 1.4164E-02 | 1.061E-03 | 0 |
| 7 | 57.92265 | -8.254E-02 | -4.23E-03 | 4.404E-03 | -1.452E-02 | 6.681E-03 | 2.03E-04 | 5.58E-04 |
| 8 | 34.81803 | -7.029E-02 | 2.9421E-02 | -1.076E-02 | -1.4E-04 | 3.42E-04 | 3.07E-05 | 0 |
| 9 | -3.732322 | -7.798E-02 | 3.8966E-02 | -2.71E-03 | -1.27E-03 | 1.57E-04 | 0 | 0 |
| 10 | -0.8002928 | -6.39E-03 | 5.213E-03 | 3.67E-04 | -1.3E-04 | -4.58E-06 | 1.39E-06 | 0 |
| 11 | -10.8696 | -4.498E-02 | 1.0501E-02 | -2.18E-03 | 2.06E-04 | -6E-06 | 3.01E-08 | 4.54E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7882 | mm | 0.0152 | printed | lens table of Table 1 in text.md |
| bf | paraxial focus from the last surface with power |  | 1.02816 | mm | 0.006 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
