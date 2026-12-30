# Miniature camera lens, 6 elements, 5.175 mm, f/2.07

- lens: US10025074B2/example-9
- source: US10025074B2
- example: Example 9, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.175
- f_number: 2.07
- half_field_deg: 34.32
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SONY CORPORATION from the patent "Imaging lens and imaging unit". It has
6 elements and 12 aspheric surfaces. The focal length is 5.175 mm at f/2.07, with a half field of
34.32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.32 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.33 | air |  |
| 2 | infinity | -0.33 | air | stop |
| 3 | 2.0152 | 0.881 | 1.535 / 56.27 | element 1, asphere |
| 4 | 135.2864 | 0.107 | air | asphere |
| 5 | 209.8366 | 0.32 | 1.635 / 23.9 | element 2, asphere |
| 6 | 4.1855 | 0.402 | air | asphere |
| 7 | 5.0029 | 0.429 | 1.535 / 56.27 | element 3, asphere |
| 8 | 6.9754 | 0.334 | air | asphere |
| 9 | -7.7121 | 0.4 | 1.635 / 23.9 | element 4, asphere |
| 10 | -6.4915 | 0.346 | air | asphere |
| 11 | -5.2869 | 0.618 | 1.535 / 56.27 | element 5, asphere |
| 12 | -3.0491 | 0.125 | air | asphere |
| 13 | 1.9287 | 0.768 | 1.535 / 56.27 | element 6, asphere |
| 14 | 1.047 | 1.001 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.4367 | 0 | -9.72736E-03 | 0 | -2.47005E-04 | 0 | -1.78252E-03 | 0 |
| 4 | 10 | 0 | -5.21377E-02 | 0 | 6.4373E-02 | 0 | -3.65371E-02 | 0 |
| 5 | 10 | -1.05893E-02 | -6.85944E-02 | -7.93513E-02 | 4.29529E-01 | -4.72744E-01 | 2.84781E-01 | -1.30904E-01 |
| 6 | -2.1351 | 3.76836E-03 | -1.00479E-01 | 9.45402E-02 | 4.98807E-02 | -3.59329E-02 | -4.34451E-03 | -1.55378E-02 |
| 7 | 0 | -1.8929E-02 | -6.3386E-02 | 2.41394E-02 | -2.39148E-02 | 5.20785E-03 | 5.08842E-03 | -8.05683E-04 |
| 8 | -12.9731 | -1.65268E-02 | -4.80518E-03 | -9.06291E-02 | 1.52376E-01 | -1.10413E-01 | -1.51032E-03 | 3.82472E-02 |
| 9 | 0 | 1.37012E-01 | -3.18743E-01 | 1.58802E-01 | 7.28286E-02 | -2.46552E-02 | -1.34941E-01 | 1.23157E-01 |
| 10 | 10 | 2.10708E-01 | -2.30084E-01 | -9.20345E-02 | 2.16573E-01 | -8.8761E-02 | -2.50632E-02 | 3.48919E-02 |
| 11 | 0.2461 | 2.2124E-01 | 8.52293E-02 | -2.21932E-01 | 6.83025E-02 | 2.6768E-02 | -1.2809E-02 | -3.48355E-03 |
| 12 | 0 | 2.73051E-02 | 1.6535E-01 | -5.97539E-02 | -2.58441E-02 | 6.86131E-03 | 3.5011E-03 | 4.29433E-04 |
| 13 | -12 | 0 | -9.82408E-02 | 0 | 2.82182E-02 | 0 | -3.20026E-03 | 0 |
| 14 | -3.5343 | -1.12939E-01 | 3.43391E-02 | -1.02159E-02 | 2.87257E-03 | 1.65912E-03 | -9.06855E-04 | -7.08944E-05 |

| surface | A10 | A11 | A12 | A14 | A16 |
|---|---|---|---|---|---|
| 3 | -1.54902E-03 | 0 | -5.70639E-04 | 1.17619E-03 | -5.76891E-04 |
| 4 | -1.38663E-03 | 0 | 7.33245E-03 | -2.88204E-03 | 3.67563E-04 |
| 5 | 3.45903E-02 | 0 | 0 | 0 | 0 |
| 6 | 1.62126E-02 | 0 | 0 | 0 | 0 |
| 7 | -2.10997E-04 | 0 | 0 | 0 | 0 |
| 8 | -1.28606E-02 | 0 | 0 | 0 | 0 |
| 9 | -3.17957E-02 | 0 | 0 | 0 | 0 |
| 10 | -8.5199E-03 | 0 | 0 | 0 | 0 |
| 11 | 3.80194E-04 | 1.26444E-03 | -3.10116E-04 | 0 | 0 |
| 12 | -3.51258E-04 | -2.09672E-04 | 6.20708E-05 | 0 | 0 |
| 13 | 1.24649E-04 | 0 | 1.19703E-06 | -8.77855E-08 | 0 |
| 14 | 2.27633E-05 | 2.63955E-05 | -5.48434E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.175 | mm | 0.0207 | printed | lens table of Example 9 in text.md |
| f_element2 | focal length of element 2 in air |  | -6.738 | mm | 0.0539 | printed | lens table of Example 9 in text.md |
| f_element6 | focal length of element 6 in air |  | -6.149 | mm | 0.0492 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop was added in the second check from the text of the patent. The table marks surface 2 as
  the stop (STO).
