# Miniature camera lens, 4 elements, 4.36 mm

- lens: US8497931B2/example-2
- source: US8497931B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.36
- f_number: 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image taking optical system and
image pickup apparatus equipped with same". It has 4 elements and 8 aspheric surfaces. The focal
length is 4.36 mm.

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
- Field: image heights up to 2.856.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.17 | air | stop |
| 2 | 1.758 | 0.69 | 1.53368 / 55.9 | element 1, asphere |
| 3 | -7.326 | 0.05 | air | asphere |
| 4 | 9.4 | 0.35 | 1.61421 / 25.6 | element 2, asphere |
| 5 | 2.029 | 0.9 | air | asphere |
| 6 | -2.781 | 0.45 | 1.53368 / 55.9 | element 3, asphere |
| 7 | -0.977 | 0.36 | air | asphere |
| 8 | -3.216 | 0.38 | 1.53368 / 55.9 | element 4, asphere |
| 9 | 2.055 | 0.82 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.1 | air |  |
| 12 | infinity | 0.4 | 1.5255 / 62.5 |  |
| 13 | infinity | 0.09 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.201 | -1.28866E-02 | -3.4772E-03 | -3.24761E-02 | 3.19247E-02 | 8.02252E-03 | -3.41915E-02 |
| 3 | 0.889 | -2.11824E-02 | 1.31154E-02 | -2.90963E-02 | 1.07345E-01 | 6.71853E-03 | -7.87256E-02 |
| 4 | -0.143 | -2.91966E-02 | -6.82619E-03 | 6.70017E-02 | 5.37757E-02 | 1.08429E-01 | -1.6383E-01 |
| 5 | -3.334 | 3.59799E-02 | 1.11407E-02 | -6.04249E-02 | 1.48819E-01 | 3.4602E-02 | -9.03667E-02 |
| 6 | -0.351 | -7.45371E-02 | 2.95904E-02 | 1.64954E-02 | -2.07768E-02 | 3.10119E-03 | 1.91666E-04 |
| 7 | -2.985 | -1.20044E-01 | 6.16549E-02 | -8.76365E-03 | 1.38155E-02 | -5.04586E-04 | -2.2558E-03 |
| 8 | -0.752 | -8.58311E-04 | -1.26174E-02 | 8.14929E-03 | -1.80902E-03 | 2.8488E-04 | -3.17689E-05 |
| 9 | -18.502 | -7.38668E-02 | 2.21581E-02 | -7.80092E-03 | 1.62771E-03 | -1.87294E-04 | 7.70351E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.36 | mm | 0.0174 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.71 | mm | 0.00684 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf` (calculated 1.71751): BF 1.71 is the sum of the rounded printed spacings
  (0.82+0.30+0.10+0.40+0.09); paraxial focus from the table is 1.7175.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this F-number.
