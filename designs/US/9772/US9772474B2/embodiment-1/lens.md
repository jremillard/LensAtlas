# Miniature camera lens, 5 elements, 3.363 mm, f/2.2

- lens: US9772474B2/embodiment-1
- source: US9772474B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.363
- f_number: 2.2
- half_field_deg: 40.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.363 mm at f/2.2, with a half field of
40.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.21 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.12491 | 0.483 | 1.5441 / 56.12 | element 1, asphere |
| 2 | 7.61015 | 0.079 | air | asphere |
| 3 | -7.69938 | 0.199 | 1.6422 / 22.41 | element 2, asphere |
| 4 | 5.35662 | 0.253 | air | asphere |
| 5 | 8.22718 | 0.202 | 1.6422 / 22.41 | element 3, asphere |
| 6 | 11.11744 | 0.432 | air | asphere |
| 7 | -3.56285 | 0.47 | 1.5441 / 56.12 | element 4, asphere |
| 8 | -1.10357 | 0.409 | air | asphere |
| 9 | -1.72267 | 0.31 | 1.5352 / 56.12 | element 5, asphere |
| 10 | 3.03581 | 0.4 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.288 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -8.2623E-03 | 1.2189E-01 | -2.4013E-01 | -1.5752E-01 | 4.3467E-01 | 9.4646E-01 | -1.9429E+00 |
| 2 | 0 | -4.9581E-02 | -3.5808E-02 | 3.346E-01 | -1.5252E-01 | -1.5352E+00 | -2.4879E+00 | 1.7228E+00 |
| 3 | 0 | 7.1731E-02 | 1.6497E-01 | 6.1642E-02 | 1.0402E-02 | -6.0268E-01 | -4.1321E+00 | 6.6338E+00 |
| 4 | 46.998 | 1.4771E-01 | 1.855E-01 | 2.8288E-01 | 6.3614E-02 | -1.2325E+00 | -2.3171E-01 | 6.3813E+00 |
| 5 | -10.748 | -2.6723E-01 | 9.1523E-02 | 1.0734E-01 | -1.6313E-02 | 2.9287E-01 | 4.879E-01 | -1.5905E+00 |
| 6 | 146.08 | -2.0219E-01 | -3.2654E-02 | 9.0312E-02 | 1.2098E-01 | 9.1563E-02 | 3.3334E-03 | -2.6678E+01 |
| 7 | 7.3348 | -5.2239E-03 | -1.5559E-02 | -3.6949E-01 | 1.5112E-03 | 4.3701E-03 | 4.6458E-03 | 4.2487E-03 |
| 8 | -3.5756 | -5.7233E-02 | 7.7914E-02 | -3.8471E-02 | 3.5527E-03 | -3.8246E-04 | 7.5333E-04 | -2.1348E-04 |
| 9 | -4.1573 | -3.4951E-02 | 1.2774E-02 | 5.1979E-04 | -2.8607E-04 | -1.6272E-05 | -2.1661E-06 | 1.4985E-06 |
| 10 | -53.959 | -5.7688E-02 | 1.4071E-02 | -4.0478E-03 | 4.0001E-04 | -3.3152E-05 | 2.6534E-07 | 1.345E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.363 | mm | 0.0135 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A16 of surfaces 7 to 10 is printed as 4.2487E+03, -2.1348E+04, 1.4985E+06 and 1.3450E+06, which is
  impossible. The minus signs of the exponents must have been lost, and they are put back here.
- Even so the outer rays do not focus. More exponents seem to be misprinted (probably A14 of surface
  2, A8 of surface 7, A16 of surface 6), and the patent gives no second table to settle them. Use
  this lens only close to the axis.
