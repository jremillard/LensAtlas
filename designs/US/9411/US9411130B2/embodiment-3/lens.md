# Miniature camera lens, 6 elements, 7.507 mm, f/1.88

- lens: US9411130B2/embodiment-3
- source: US9411130B2
- example: Embodiment 3, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.507
- f_number: 1.88
- half_field_deg: 33.29
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens and
electronic apparatus". It has 6 elements and 12 aspheric surfaces. The focal length is 7.507 mm at
f/1.88, with a half field of 33.29 degrees.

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
- Half field: 33.29 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.128 | 1.38 | 1.53113 / 55.75 | element 1, asphere |
| 2 | -14.477 | 0.1 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 7.568 | 0.58 | 1.65055 / 21.53 | element 2, asphere |
| 5 | 2.818 | 0.854 | air | asphere |
| 6 | -24.07 | 0.76 | 1.53113 / 55.75 | element 3, asphere |
| 7 | -17.372 | 0.151 | air | asphere |
| 8 | 13.363 | 0.67 | 1.65055 / 21.53 | element 4, asphere |
| 9 | 14.44 | 0.477 | air | asphere |
| 10 | -102.541 | 1.28 | 1.53113 / 55.75 | element 5, asphere |
| 11 | -1.821 | 0.233 | air | asphere |
| 12 | -9.593 | 0.58 | 1.53113 / 55.75 | element 6, asphere |
| 13 | 1.901 | 0.587 | air | asphere |
| 14 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 3.462E-04 | 3.298E-05 | 8.641E-06 | 4.862E-06 | 0 |
| 2 | 0 | 9.353E-03 | -7.256E-04 | -1.963E-05 | 5.051E-06 | 0 |
| 4 | 0 | -1.142E-02 | 4.812E-03 | -1.163E-03 | 9.029E-05 | 0 |
| 5 | 0 | -2.455E-02 | 8.136E-03 | -1.929E-03 | 2.645E-04 | 0 |
| 6 | 0 | -1.06E-02 | -2.917E-04 | 4.109E-06 | 1.614E-04 | 0 |
| 7 | 0 | -2.068E-02 | 9.103E-04 | 1.944E-04 | 5.609E-05 | 0 |
| 8 | 0 | -2.026E-02 | 6.927E-04 | 4.334E-04 | -5.343E-05 | 0 |
| 9 | 0 | -1.691E-02 | 8.455E-04 | 1.289E-04 | -1.303E-05 | 0 |
| 10 | 0 | -1.452E-02 | 1.497E-03 | -4.572E-05 | -7.887E-07 | 0 |
| 11 | -5.954 | -1.065E-02 | 3.008E-03 | -2.247E-04 | 5.126E-06 | 0 |
| 12 | 3.429 | -1.03E-02 | 1.918E-03 | -1.02E-04 | 1.966E-06 | 0 |
| 13 | -9.084 | -1.201E-02 | 1.15E-03 | -8.47E-05 | 3.014E-06 | -3.98E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.507 | mm | 0.03 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.29 deg | 4.9 | mm | 0.098 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
