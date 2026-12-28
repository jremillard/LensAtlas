# Miniature camera lens, 5 elements, 5.68 mm, f/2.21

- lens: US10809494B2/example-1
- source: US10809494B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.68
- f_number: 2.21
- half_field_deg: 21.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 5.68 mm at f/2.21, with a half field of 21.8 degrees.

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
- Half field: 21.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.7967 | air | stop |
| 2 | 1.4102 | 1.0512 | 1.544 / 55.86 | element 1, asphere |
| 3 | -57.4281 | 0.2587 | air | asphere |
| 4 | -4.0986 | 0.23 | 1.661 / 20.37 | element 2, asphere |
| 5 | 4.2034 | 0.2376 | air | asphere |
| 6 | 5.8539 | 0.27 | 1.661 / 20.37 | element 3, asphere |
| 7 | 6.5491 | 1.0994 | air | asphere |
| 8 | -3.5 | 0.325 | 1.544 / 55.86 | element 4, asphere |
| 9 | -196.4474 | 0.1085 | air | asphere |
| 10 | -94.9642 | 0.7195 | 1.661 / 20.37 | element 5, asphere |
| 11 | -8.261 | 0.1 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.17 |  |
| 13 | infinity | 0.6406 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.407693E-03 | -5.474699E-03 | 1.157969E-02 | -1.021762E-02 | 3.067366E-03 | 0 | 0 |
| 3 | 0 | 8.992907E-02 | -3.751727E-02 | -1.783428E-02 | 3.702434E-02 | -1.337892E-02 | 0 | 0 |
| 4 | 0 | 3.109713E-01 | -4.340164E-01 | 4.098591E-01 | -2.34635E-01 | 2.750061E-01 | -3.060518E-01 | 1.200984E-01 |
| 5 | 0 | 2.229563E-01 | -9.051976E-01 | 4.865945E+00 | -1.915265E+01 | 4.445913E+01 | -5.293288E+01 | 2.560609E+01 |
| 6 | 0 | -1.633799E-01 | -4.141071E-01 | 3.028476E+00 | -1.15169E+01 | 2.479507E+01 | -2.749487E+01 | 1.237204E+01 |
| 7 | 0 | -5.007662E-02 | 4.421675E-05 | 4.734433E-01 | -1.395972E+00 | 2.639468E+00 | -2.568046E+00 | 7E-01 |
| 8 | 0 | 1.582924E-02 | -1.193175E-01 | 1.467223E-01 | -7.789333E-02 | 2.200698E-02 | -3.175992E-03 | 1.818016E-04 |
| 9 | 0 | 1.243904E-01 | -2.014576E-01 | 1.218527E-01 | -3.891744E-02 | 7.063018E-03 | -8.917531E-04 | 7.673108E-05 |
| 10 | 0 | 5.814651E-02 | -4.068109E-02 | -2.028018E-02 | 2.920151E-02 | -1.174178E-02 | 2.094079E-03 | -1.419559E-04 |
| 11 | 0 | -4.340858E-02 | 2.026847E-02 | -6.462364E-03 | -1.96131E-03 | 1.919025E-03 | -4.487499E-04 | 3.52936E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.68 | mm | 0.0227 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.8 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- A10 of surface 9 is printed as −3.691744E−02; it is read as −3.891744E−02, without which the
  full-field ray fails.
