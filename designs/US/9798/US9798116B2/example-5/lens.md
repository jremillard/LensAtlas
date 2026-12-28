# Miniature camera lens, 5 elements, 4.16 mm, f/2.2

- lens: US9798116B2/example-5
- source: US9798116B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.16
- f_number: 2.2
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU., LTD. from the patent "Imaging lens composed of six optical
elements". It has 5 elements and 12 aspheric surfaces. The focal length is 4.16 mm at f/2.2, with a
half field of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.299 | air | stop |
| 2 | 1.619 | 0.522 | 1.544 / 55.57 | element 1, asphere |
| 3 | 7.865 | 0.126 | air | asphere |
| 4 | 2.737 | 0.22 | 1.639 / 23.23 | element 2, asphere |
| 5 | 1.678 | 0.456 | air | asphere |
| 6 | -14.973 | 0.36 | 1.544 / 55.57 | element 3, asphere |
| 7 | -2.552 | 0.453 | air | asphere |
| 8 | -0.805 | 0.351 | 1.639 / 23.23 | element 4, asphere |
| 9 | -1.138 | 0.035 | air | asphere |
| 10 | 2.288 | 1.269 | 1.544 / 55.57 | element 5, asphere |
| 11 | 2.188 | 0.2 | air | asphere |
| 12 | infinity | 0.2 | 1.535 / 55.66 | asphere |
| 13 | infinity | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.451 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 4.775E-03 | 3.436E-02 | -5.522E-02 | 6.881E-05 | 9.966E-02 | -7.794E-02 | 0 |
| 3 | -1.592 | -7.694E-02 | 1.107E-01 | -7.825E-02 | -1.783E-02 | 4.318E-02 | -3.982E-02 | 0 |
| 4 | -23.41 | -1.26E-01 | 1.146E-01 | 1.4E-02 | -1.43E-01 | 4.329E-02 | 1.527E-02 | 0 |
| 5 | -7.96 | 2.184E-04 | 2.768E-02 | 1.371E-01 | -2.416E-01 | 1.558E-01 | -2.441E-02 | 0 |
| 6 | 0 | -9.638E-02 | -3.27E-02 | 4.02E-02 | -4.716E-03 | 2.076E-02 | 6.126E-02 | -4.84E-02 |
| 7 | 3.448 | -2.532E-02 | -3.623E-02 | 3.471E-02 | 4.44E-02 | -1.989E-04 | 1.857E-03 | 0 |
| 8 | -3.751 | -7.993E-02 | -9.851E-03 | 1.205E-01 | -4.72E-02 | -7.712E-03 | 3.133E-03 | 6.918E-04 |
| 9 | -0.7262 | 1.167E-01 | -3.821E-02 | 2.258E-02 | 9.711E-03 | -3.071E-03 | -2.652E-03 | 7.605E-04 |
| 10 | -25.96 | -1.127E-01 | 6.623E-02 | -4.194E-02 | 2.106E-02 | -5.881E-03 | 8.25E-04 | -4.611E-05 |
| 11 | -10.41 | -4.821E-02 | 1.759E-02 | -7.469E-03 | 2.171E-03 | -3.86E-04 | 3.81E-05 | -1.572E-06 |
| 12 | 0 | -5.471E-04 | -3.314E-04 | -1.474E-05 | 4.112E-06 | 0 | 0 | 0 |
| 13 | 0 | 3.6E-03 | -6.68E-04 | -1.517E-05 | 3.031E-06 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.16 | mm | 0.0166 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.35 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.0 deg | 3.06 | mm | 0.0612 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf` (calculated 1.44219): printed bf 1.35 is from surface 11 with the plano
  aspheric element 12-13 counted geometrically and only the IR filter (surf 14) as t/n
  (0.2+0.2+0.3+0.3/1.517+0.451=1.349); the program's definition does not match this.
