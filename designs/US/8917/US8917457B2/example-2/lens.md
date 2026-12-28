# Miniature camera lens, 5 elements, 4.956 mm, f/2.88

- lens: US8917457B2/example-2
- source: US8917457B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.956
- f_number: 2.88
- half_field_deg: 36.37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Imaging lens,
imaging optical device, and digital equipment". It has 5 elements and 10 aspheric surfaces. The
focal length is 4.956 mm at f/2.88, with a half field of 36.37 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 3 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.366 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.571 | 0.875 | 1.5447 / 56.15 | element 1, asphere |
| 2 | 15.189 | 0.055 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 7.824 | 0.1 | 1.632 / 23.41 | element 2, asphere |
| 5 | 1.95 | 0.308 | air | asphere |
| 6 | 40.312 | 0.412 | 1.632 / 23.41 | element 3, asphere |
| 7 | -17.171 | 0.761 | air | asphere |
| 8 | -5.611 | 1.021 | 1.5447 / 56.15 | element 4, asphere |
| 9 | -1.402 | 0.584 | air | asphere |
| 10 | -2.423 | 0.45 | 1.5447 / 56.15 | element 5, asphere |
| 11 | 3.471 | 0.44 | air | asphere |
| 12 | infinity | 0.145 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.8313 | -1.0268E-02 | -4.2689E-03 | -4.3147E-03 | 4.2401E-03 | -2.4172E-03 | -7.5305E-04 |
| 2 | 68.651 | 8.9811E-02 | -2.9703E-02 | 6.1974E-02 | -1.1922E-02 | 2.5853E-02 | 1.7162E-02 |
| 4 | -70 | -5.6006E-02 | 1.071E-01 | -1.7971E-01 | 8.7586E-02 | -2.3393E-03 | 9.7877E-05 |
| 5 | -8.8402 | 3.9474E-02 | 7.2314E-02 | -1.2762E-01 | 9.1917E-02 | -2.7951E-02 | 2.616E-04 |
| 6 | 70 | -5.2533E-03 | -3.9345E-03 | 2.2647E-02 | -9.9634E-03 | 6.7941E-03 | -5.7345E-03 |
| 7 | -70 | -7.644E-04 | 8.4281E-03 | -1.8005E-02 | 1.6989E-02 | -4.8745E-03 | -2.5855E-04 |
| 8 | 3.2625 | -1.6212E-02 | 1.1989E-02 | -2.2181E-03 | -6.2548E-04 | 4.6498E-04 | -7.1685E-05 |
| 9 | -2.8792 | -4.2948E-02 | 1.0855E-02 | -7.1437E-04 | 4.395E-04 | -7.5454E-05 | -1.0303E-06 |
| 10 | -7.5911 | -4.3692E-02 | 1.1221E-02 | -3.0259E-04 | -1.7435E-04 | 2.2224E-05 | -8.5489E-07 |
| 11 | -22.43 | -2.5878E-02 | 4.0604E-03 | -6.4925E-04 | 7.1685E-05 | -4.1703E-06 | 9.6628E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.956 | mm | 0.0198 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.051 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.366 deg | 3.678 | mm | 0.0736 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
