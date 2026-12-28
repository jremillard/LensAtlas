# Miniature camera lens, 5 elements, 3.822 mm, f/2.53

- lens: US9494773B2/embodiment-6
- source: US9494773B2
- example: Embodiment 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.822
- f_number: 2.53
- half_field_deg: 35.71
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Image pickup lens". It has 5 elements
and 10 aspheric surfaces. The focal length is 3.822 mm at f/2.53, with a half field of 35.71
degrees.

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
- Half field: 35.71 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.145 | air | stop |
| 2 | 1.533 | 0.55 | 1.5251 / 56.27 | element 1, asphere |
| 3 | -5.177 | 0.025 | air | asphere |
| 4 | 48.409 | 0.3 | 1.6142 / 25.58 | element 2, asphere |
| 5 | 2.251 | 0.484 | air | asphere |
| 6 | -10.434 | 0.431 | 1.5251 / 56.27 | element 3, asphere |
| 7 | -3.504 | 0.12 | air | asphere |
| 8 | -1.397 | 0.347 | 1.5251 / 56.27 | element 4, asphere |
| 9 | -1.558 | 0.227 | air | asphere |
| 10 | 2.373 | 0.871 | 1.5251 / 56.27 | element 5, asphere |
| 11 | 1.406 | 0.3 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.652 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.684 | 3.047E-02 | 1.551E-02 | -4.998E-02 | -6.136E-02 | -6.908E-02 | 0 | 0 |
| 3 | 13.96 | 8.522E-02 | -2.567E-01 | 2.217E-01 | -1.726E-01 | -5.786E-02 | 0 | 0 |
| 4 | 0 | 3.763E-02 | -2.761E-02 | -1.429E-01 | 2.928E-01 | -1.442E-01 | 0 | 0 |
| 5 | 1.954 | -5.319E-02 | 2.112E-01 | -3.525E-01 | 3.538E-01 | -9.963E-02 | 0 | 0 |
| 6 | 36.31 | -1.312E-01 | -3.502E-02 | 1.689E-01 | -7.447E-02 | -3.928E-02 | 1.025E-02 | 0 |
| 7 | 0 | -4.673E-02 | -5.638E-02 | 1.171E-01 | -3.44E-02 | 4.136E-04 | 5.085E-04 | 0 |
| 8 | -7.396 | 8.896E-02 | -2.485E-02 | -7.404E-02 | 7.842E-02 | -2.094E-02 | -1.782E-04 | 0 |
| 9 | -8.09 | -6.682E-02 | 1.501E-01 | -1.643E-01 | 8.83E-02 | -1.837E-02 | 4.846E-04 | 0 |
| 10 | 0 | -2.552E-01 | 6.431E-02 | -4.729E-03 | 3.142E-05 | -6.341E-05 | -1.386E-06 | 0 |
| 11 | -2.923 | -1.425E-01 | 6.444E-02 | -2.211E-02 | 4.792E-03 | -5.929E-04 | 3.279E-05 | -2.846E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.822 | mm | 0.0153 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.71 deg | 2.791 | mm | 0.0558 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
