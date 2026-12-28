# Miniature camera lens, 4 elements, 3.59 mm, f/2.6

- lens: US8314999B1/embodiment-3
- source: US8314999B1
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.59
- f_number: 2.6
- half_field_deg: 26.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image lens assembly".
It has 4 elements and 8 aspheric surfaces. The focal length is 3.59 mm at f/2.6, with a half field
of 26.5 degrees.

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
- Half field: 26.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.13 | air | stop |
| 2 | 1.36835 | 0.549 | 1.544 / 55.9 | element 1, asphere |
| 3 | -17.1803 | 0.08 | air | asphere |
| 4 | -9.7581 | 0.514 | 1.632 / 23.4 | element 2, asphere |
| 5 | 4.3547 | 0.64 | air | asphere |
| 6 | 7.0047 | 0.487 | 1.544 / 55.9 | element 3, asphere |
| 7 | 1.87974 | 0.082 | air | asphere |
| 8 | 1.12073 | 0.56 | 1.53 / 55.8 | element 4, asphere |
| 9 | 1.428 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.295 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.02402 | 1.5918E-01 | -1.29385E-01 | -2.35353E-02 | -2.13097E-01 | 3.90989E-01 | -6.08964E-01 | -6.99564E-02 |
| 3 | 0 | -2.31984E-01 | 9.89207E-02 | -1.32848E-01 | -8.84563E-02 | 2.11291E-01 | -9.79602E-02 | -2.67652E-01 |
| 4 | -1 | -1.71533E-01 | 2.42954E-01 | -1.33253E-01 | 2.18534E-01 | 1.19355E-01 | -6.17068E-01 | 4.54393E-01 |
| 5 | 8.24037 | 2.6503E-02 | 6.83121E-02 | 2.948E-01 | -2.19351E-01 | -4.78182E-01 | 1.38108E+00 | -8.51631E-01 |
| 6 | -1 | 6.01072E-02 | -4.32251E-01 | 5.03268E-01 | -3.51043E-01 | 1.04182E-01 | -2.60374E-02 | 0 |
| 7 | -9.09827 | -8.6311E-02 | 5.30131E-02 | -4.97296E-02 | 1.94631E-02 | -4.55048E-03 | 4.87214E-04 | 0 |
| 8 | -0.622342 | -6.11125E-01 | 5.16194E-01 | -3.42037E-01 | 1.22729E-01 | -2.10981E-02 | 1.2474E-03 | 0 |
| 9 | -0.849467 | -3.5602E-01 | 2.23321E-01 | -1.09078E-01 | 2.93051E-02 | -4.04454E-03 | 2.44798E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.59 | mm | 0.0144 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.35 | mm | 0.0188 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.7 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.89 | mm | 0.0391 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.02 | mm | 0.0482 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
