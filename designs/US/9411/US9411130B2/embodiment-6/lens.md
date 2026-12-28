# Miniature camera lens, 6 elements, 7.499 mm, f/1.87

- lens: US9411130B2/embodiment-6
- source: US9411130B2
- example: Embodiment 6, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.499
- f_number: 1.87
- half_field_deg: 33.29
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens and
electronic apparatus". It has 6 elements and 12 aspheric surfaces. The focal length is 7.499 mm at
f/1.87, with a half field of 33.29 degrees.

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
| 1 | 3.254 | 1.3 | 1.53113 / 55.75 | element 1, asphere |
| 2 | -168.863 | 0.1 | air | asphere |
| 3 | infinity | 0.279 | air | stop |
| 4 | 7.368 | 0.58 | 1.65055 / 21.53 | element 2, asphere |
| 5 | 3.086 | 0.683 | air | asphere |
| 6 | 13.524 | 0.81 | 1.53113 / 55.75 | element 3, asphere |
| 7 | 15.937 | 0.187 | air | asphere |
| 8 | 10.98 | 0.65 | 1.65055 / 21.53 | element 4, asphere |
| 9 | 11.283 | 0.448 | air | asphere |
| 10 | 49.961 | 1.54 | 1.53113 / 55.75 | element 5, asphere |
| 11 | -1.223 | 0.15 | air | asphere |
| 12 | -5.82 | 0.58 | 1.53113 / 55.75 | element 6, asphere |
| 13 | 1.315 | 0.693 | air | asphere |
| 14 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 5.624E-04 | 2.379E-04 | -2.297E-05 | 1.041E-05 | 0 |
| 2 | 0 | 8.828E-04 | 1.019E-03 | -2.116E-04 | 1.383E-05 | 0 |
| 4 | 0 | -1.694E-02 | 4.645E-03 | -9.747E-04 | 6.047E-05 | 0 |
| 5 | 0 | -2.088E-02 | 5.705E-03 | -1.185E-03 | 1.171E-04 | 0 |
| 6 | 0 | -6.293E-03 | -5.25E-04 | -1.075E-04 | -1.686E-05 | 0 |
| 7 | 0 | -2.06E-02 | 1.954E-03 | -4.099E-04 | 3.549E-05 | 0 |
| 8 | 0 | -3.143E-02 | 9.862E-04 | 7.177E-04 | -6.576E-05 | 0 |
| 9 | 0 | -2.538E-02 | 1.206E-03 | 1.758E-04 | -1.109E-05 | 0 |
| 10 | 0 | -1.537E-02 | 2.332E-03 | -2.535E-04 | 8.048E-06 | 0 |
| 11 | -4.537 | -1.962E-02 | 4.913E-03 | -3.619E-04 | 7.981E-06 | 0 |
| 12 | 0.523 | -5.214E-03 | 1.608E-03 | -9.109E-05 | 1.796E-06 | 0 |
| 13 | -8.587 | -1.201E-02 | 1.357E-03 | -1.009E-04 | 3.645E-06 | -5.17E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.499 | mm | 0.03 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.29 deg | 4.9 | mm | 0.098 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
