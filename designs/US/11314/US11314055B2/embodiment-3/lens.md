# Miniature camera lens, 6 elements, 3.5 mm, f/1.8

- lens: US11314055B2/embodiment-3
- source: US11314055B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.5
- f_number: 1.8
- half_field_deg: 41.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including six lenses of +−+−+− refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.5 mm at f/1.8, with a half field of 41.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.253 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.812 | 0.3 | 1.5445 / 55.99 | element 1, asphere |
| 2 | 2.031 | 0.082 | air | asphere |
| 3 | 1.914 | 0.22 | 1.6614 / 20.41 | element 2, asphere |
| 4 | 1.635 | 0.06 | air | asphere |
| 5 | 1.998 | 0.552 | 1.5445 / 55.99 | element 3, asphere |
| 6 | 41.327 | 0.388 | air | asphere |
| 7 | -38.746 | 0.252 | 1.6355 / 23.97 | element 4, asphere |
| 8 | 5.751 | 0.205 | air | asphere |
| 9 | -10.985 | 1.077 | 1.5445 / 55.99 | element 5, asphere |
| 10 | -1.258 | 0.376 | air | asphere |
| 11 | 2.184 | 0.427 | 1.5352 / 56.12 | element 6, asphere |
| 12 | 0.838 | 0.555 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.297 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.26281 | -1.3927E-02 | 2.242E-02 | -5.2493E-02 | 3.26E-02 | -1.4905E-02 | 0 | 0 |
| 2 | -7.6515 | -3.7992E-02 | 1.7184E-01 | -4.1667E-01 | 3.267E-01 | -7.6501E-02 | 0 | 0 |
| 3 | 0.77533 | -3.0065E-01 | 4.343E-01 | -8.7024E-01 | 8.9817E-01 | -3.9243E-01 | 5.5337E-02 | 0 |
| 4 | -2.3308 | -2.2454E-01 | 4.6638E-01 | -9.8511E-01 | 1.1421E+00 | -6.0353E-01 | 9.9966E-02 | 0 |
| 5 | 1.8119 | -1.5142E-01 | 2.332E-01 | -5.4715E-01 | 5.0075E-01 | -2.0803E-01 | 0 | 0 |
| 6 | 68.334 | -4.4092E-02 | -1.4425E-02 | 3.5587E-02 | -1.7455E-01 | 1.8188E-01 | -1.0276E-01 | 2.7661E-02 |
| 7 | -68.889 | -2.7776E-01 | 4.4011E-02 | 1.3771E-02 | -1.2129E-01 | 1.6748E-01 | -6.303E-02 | 0 |
| 8 | -9.6937 | -1.9129E-01 | 2.7422E-03 | 1.6644E-01 | -3.3033E-01 | 3.577E-01 | -1.7918E-01 | 3.2925E-02 |
| 9 | 56.57 | 9.6059E-03 | -8.6205E-02 | 7.6324E-02 | -8.3995E-02 | 6.0631E-02 | -1.5864E-02 | 0 |
| 10 | -1.7405 | -1.0541E-02 | 2.3564E-02 | -6.8394E-02 | 6.8723E-02 | -3.8279E-02 | 1.1399E-02 | -1.3357E-03 |
| 11 | -29.683 | -1.3884E-01 | 4.9413E-02 | -1.0153E-02 | 1.7506E-03 | -2.4784E-04 | 2.2125E-05 | -8.6285E-07 |
| 12 | -4.1385 | -7.7834E-02 | 3.1677E-02 | -8.8281E-03 | 1.6269E-03 | -1.9312E-04 | 1.3196E-05 | -3.871E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
