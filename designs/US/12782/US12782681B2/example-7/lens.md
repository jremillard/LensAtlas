# Wide-angle lens, 6 elements, 2.963 mm, f/2.57

- lens: US12782681B2/example-7
- source: US12782681B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.963
- f_number: 2.57
- half_field_deg: 52.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus,
and lens apparatus". It has 6 elements and 12 aspheric surfaces. The focal length is 2.963 mm at
f/2.57, with a half field of 52.6 degrees.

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
- Half field: 52.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.538 | 0.4 | 1.5439 / 56 | element 1, asphere |
| 2 | 2.004 | 0.75 | air | asphere |
| 3 | infinity | 0.09 | air | stop |
| 4 | -18.22 | 0.85 | 1.5439 / 56 | element 2, asphere |
| 5 | -2.042 | 0.07 | air | asphere |
| 6 | 5.785 | 1.22 | 1.5439 / 56 | element 3, asphere |
| 7 | -2.686 | 0.05 | air | asphere |
| 8 | -7.121 | 0.3 | 1.6707 / 19.3 | element 4, asphere |
| 9 | 8.8 | 0.33 | air | asphere |
| 10 | 2.576 | 0.55 | 1.5439 / 56 | element 5, asphere |
| 11 | 3.399 | 0.65 | air | asphere |
| 12 | 2.148 | 0.6 | 1.6391 / 23.5 | element 6, asphere |
| 13 | 1.542 | 0.58 | air | asphere |
| 14 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -6.28931 | 4.16536E-02 | -1.27342E-02 | 2.04754E-03 | -1.38619E-04 | 0 |
| 2 | -7.13889 | 1.9969E-01 | -1.08505E-02 | -2.1495E-04 | 2.358E-02 | 0 |
| 4 | 0 | -6.01295E-02 | -5.30816E-02 | 4.26704E-02 | -7.62943E-02 | 0 |
| 5 | 0 | -5.08759E-02 | -2.02665E-02 | 6.23772E-03 | -1.1512E-02 | 0 |
| 6 | 0 | -6.4375E-03 | -4.76298E-03 | 2.66962E-04 | 0 | 0 |
| 7 | 0 | -6.02636E-02 | 2.87875E-02 | -6.34031E-03 | 0 | 0 |
| 8 | 0 | -5.17712E-02 | 3.57924E-02 | -7.0199E-03 | 0 | 0 |
| 9 | 0 | -9.45214E-03 | 1.96647E-02 | -3.46866E-03 | 0 | 0 |
| 10 | 0 | -2.47074E-02 | -2.47926E-03 | 2.66088E-04 | -3.24499E-05 | 0 |
| 11 | 0 | 2.58321E-03 | -7.89756E-03 | 1.20035E-03 | -9.34877E-05 | 0 |
| 12 | -0.36337 | -1.02392E-01 | 1.79814E-02 | -2.19312E-03 | 4.626E-05 | -2.34196E-07 |
| 13 | -3.17912 | -5.13866E-02 | 1.16378E-02 | -1.61568E-03 | 1.09141E-04 | -2.91799E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.963 | mm | 0.0119 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.31 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 52.6 deg | 3.88 | mm | 0.0776 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf` (calculated 1.31879): the printed rows (two-decimal spacings) give a
  paraxial focus slightly different from the printed BF.
- **Doubtful value** `ih` (calculated 2.73946): the printed height is that without distortion.
