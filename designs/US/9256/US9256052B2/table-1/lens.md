# Miniature camera lens, 5 elements, 2.435 mm, f/2

- lens: US9256052B2/table-1
- source: US9256052B2
- example: Table 1, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.435
- f_number: 2
- half_field_deg: 42.95
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Wide-angle lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.435 mm at f/2, with a half field of
42.95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.662486 | 0.9739534 | 1.535 / 56.07 | element 1, asphere |
| 2 | 1.846327 | 2.751026 | air | asphere |
| 3 | -2.06604 | 0.456239 | 1.544 / 56.09 | element 2, asphere |
| 4 | 34.22386 | 0.3403792 | air | asphere |
| 5 | 2.631254 | 1.414948 | 1.589 / 61.15 | element 3, asphere |
| 6 | -4.447667 | 0.4676587 | air | asphere |
| 7 | infinity | -0.05252407 | air | stop |
| 8 | 2.153787 | 0.953907 | 1.544 / 56.09 | element 4, asphere |
| 9 | -3.023499 | 0.1041318 | air | asphere |
| 10 | -2.004093 | 0.4832932 | 1.636 / 23.9 | element 5, asphere |
| 11 | -17.17553 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.17 |  |
| 13 | infinity | 2.3 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.17 |  |
| 15 | infinity | 0.08561348 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 8.44162E-04 | -7.51E-07 | -1.3E-05 | 8.87E-07 |
| 2 | -0.9256385 | 1.0994601E-02 | 5.90234E-04 | 2.0566E-04 | -4.72E-05 |
| 3 | -0.4675223 | 1.7766712E-02 | 4.490741E-03 | -5.38945E-04 | -1.91E-05 |
| 4 | 0 | 2.0306413E-02 | 2.242534E-03 | 1.926433E-03 | -9.66E-05 |
| 5 | 1.499351 | -1.8645327E-02 | -1.2840674E-02 | 4.038897E-03 | -1.603134E-03 |
| 6 | -34.5342 | -3.7031874E-02 | 1.6684016E-02 | -8.666082E-03 | 2.010511E-03 |
| 8 | 1.148442 | -1.3270099E-02 | -1.7000495E-02 | 5.022185E-03 | -1.087914E-03 |
| 9 | 0 | 2.3735484E-02 | -3.058884E-03 | -1.3639973E-02 | 7.954745E-03 |
| 10 | -3.547558 | 1.4135181E-01 | -1.0551235E-01 | 2.0628274E-02 | -2.36901E-04 |
| 11 | -1608.029 | 1.7146971E-01 | -3.4919122E-02 | -1.7322265E-02 | 7.42203E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.435 | mm | 0.00974 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
