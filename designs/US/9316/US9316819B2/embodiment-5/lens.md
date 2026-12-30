# Wide-angle lens, 3 elements, 1.5 mm, f/1.85

- lens: US9316819B2/embodiment-5
- source: US9316819B2
- example: Embodiment 5, in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.5
- f_number: 1.85
- half_field_deg: 45.1
- wavelength_um: 0.83
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system". It has 3
elements and 6 aspheric surfaces. The focal length is 1.5 mm at f/1.85, with a half field of 45.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.83 um.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.467 | 0.677 | 1.569 | element 1, asphere |
| 2 | -1.006 | -0.089 | air | asphere |
| 3 | infinity | 0.42 | air |  |
| 4 | -0.431 | 0.607 | 1.569 | element 2, asphere |
| 5 | -0.25 | 0.026 | air | asphere |
| 6 | -0.969 | 0.38 | 1.569 | element 3, asphere |
| 7 | 0.592 | 0.32 | air | asphere |
| 8 | infinity | 0.3 | 1.517 |  |
| 9 | infinity | 0.2231 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -19.02 | 6.4127E-01 | -1.6658E+01 | 1.4991E+02 | -7.3813E+02 | 1.8104E+03 | -1.7851E+03 | 0 |
| 2 | -28.978 | -3.4861E+00 | 3.1572E+01 | -2.9802E+02 | 2.0044E+03 | -7.5624E+03 | 1.1759E+04 | 0 |
| 4 | -0.35042 | -3.1525E+00 | 6.5038E+01 | -5.6887E+02 | 3.0475E+03 | -7.9904E+03 | 8.425E+03 | 0 |
| 5 | -3.3265 | -3.5717E+00 | 1.9678E+01 | -6.6722E+01 | 1.2791E+02 | -1.1159E+02 | 2.9689E+01 | 0 |
| 6 | -64.241 | 1.2312E+00 | -2.8828E+00 | 2.7424E+00 | -3.7008E-02 | -1.9881E+00 | 1.4226E+00 | -3.1501E-01 |
| 7 | -23.035 | -7.1902E-01 | 2.8905E+00 | -6.6114E+00 | 8.3281E+00 | -5.8095E+00 | 2.0974E+00 | -3.0514E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.5 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
