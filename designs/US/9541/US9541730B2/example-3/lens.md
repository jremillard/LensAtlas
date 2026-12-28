# Miniature camera lens, 7 elements, 6.32 mm, f/2.6

- lens: US9541730B2/example-3
- source: US9541730B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.32
- f_number: 2.6
- half_field_deg: 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 6.32 mm at f/2.6, with a half field of 32.3 degrees.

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
- Half field: 32.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.081 | 0.68 | 1.5346 / 56.1 | element 1, stop, asphere |
| 2 | 20.921 | 0.08 | air | asphere |
| 3 | 70.779 | 0.29 | 1.6355 / 24 | element 2, asphere |
| 4 | 8.233 | 1.201 | air | asphere |
| 5 | -7.147 | 0.343 | 1.6355 / 24 | element 3, asphere |
| 6 | -10.623 | 0.221 | air | asphere |
| 7 | -6.248 | 0.414 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -3.507 | 0.047 | air | asphere |
| 9 | 17.703 | 0.51 | 1.6355 / 24 | element 5, asphere |
| 10 | 8.206 | 0.283 | air | asphere |
| 11 | 11.066 | 0.677 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 8.979 | 0.247 | air | asphere |
| 13 | 33.195 | 0.963 | 1.5346 / 56.1 | element 7, asphere |
| 14 | 3.725 | 0.2 | air | asphere |
| 15 | infinity | 0.2 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.628 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.316E-03 | -6.966E-04 | -8.666E-04 | -8.91E-04 | 7.588E-04 | -3.174E-04 | -3.121E-04 |
| 2 | 0 | -6.708E-02 | 3.193E-02 | 1.178E-04 | -3.199E-03 | -1.616E-03 | -1.742E-04 | 3.39E-04 |
| 3 | 0 | -7.504E-02 | 6.484E-02 | -7.363E-03 | -4.744E-03 | -6.707E-04 | 6.906E-04 | 3.379E-04 |
| 4 | 0 | -5.473E-03 | 4.021E-02 | -4.702E-03 | -2.717E-03 | 1.284E-03 | 3.257E-04 | 7.159E-05 |
| 5 | 0 | -3.325E-02 | 7.261E-03 | 4.647E-04 | 1.109E-03 | 2.867E-04 | -1.887E-05 | -2.57E-05 |
| 6 | 0 | -4.105E-02 | 3.279E-05 | 1.9E-03 | 2.365E-04 | 3.118E-05 | 2.388E-04 | -2.065E-05 |
| 7 | 0 | -9.376E-03 | -1.369E-02 | 7.969E-03 | -4.465E-06 | -3.255E-03 | 1.808E-03 | -2.768E-04 |
| 8 | 0 | -6.996E-03 | 1.005E-02 | -1.165E-03 | -3.518E-03 | 2.675E-03 | -6.821E-04 | 5.876E-05 |
| 9 | 0 | -2.105E-02 | 2.209E-03 | -4.117E-03 | -1.343E-04 | 8.072E-04 | -2.255E-04 | 1.704E-05 |
| 10 | 0 | -1.872E-02 | -1.529E-03 | -4.349E-05 | 1.085E-05 | 1.56E-05 | 2.371E-06 | -6.171E-07 |
| 11 | 0 | -3.607E-02 | 1.638E-03 | 1.66E-04 | 1.373E-05 | 1.855E-06 | 2.7E-07 | -1.163E-07 |
| 12 | 0 | -1.004E-02 | -8.471E-04 | 9.471E-05 | 2.438E-06 | -1.674E-06 | -1.484E-07 | 2.57E-08 |
| 13 | 0 | -2.975E-02 | 8.262E-03 | -1.318E-03 | 1.029E-04 | -1.209E-05 | 1.657E-06 | -7.825E-08 |
| 14 | 0 | -4.975E-02 | 9.427E-03 | -1.767E-03 | 2.35E-04 | -2.032E-05 | 9.663E-07 | -1.916E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.32 | mm | 0.0253 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
