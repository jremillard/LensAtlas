# Wide-angle lens, 6 elements, 11.7 mm, f/2.8

- lens: US10976522B2/table-26
- source: US10976522B2
- example: Table 26, TABLE-US-00026 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.7
- f_number: 2.8
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by HOYA CORPORATION from the patent "Imaging optical system". It has 6 elements
and 8 aspheric surfaces. The focal length is 11.7 mm at f/2.8, with a half field of 47.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.02 | 7.972 | 1.55332 / 71.7 | element 1, asphere |
| 2 | 6.905 | 1.357 | air | asphere |
| 3 | 44.634 | 2.206 | 1.82115 / 24.1 | element 2, asphere |
| 4 | 11.929 | 5.38 | air | asphere |
| 5 | infinity | 0.187 | air | stop |
| 6 | 5.89 | 1.169 | 1.55332 / 71.7 | element 3, asphere |
| 7 | 8.86 | 0.1 | air | asphere |
| 8 | 6.835 | 1.806 | 1.55032 / 75.5 | element 4 |
| 9 | -6.811 | 0.7 | 2.001 / 29.1 | element 5 |
| 10 | -126.059 | 0.1 | air |  |
| 11 | 5.549 | 3.072 | 1.55332 / 71.7 | element 6, asphere |
| 12 | -7.842 | 2.055 | air | asphere |
| 13 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | -8.41842E-04 | 5.97786E-05 | 3.44054E-06 | -1.20121E-06 | 5.22291E-08 | -9.74409E-10 | 7.80981E-12 |
| 2 | -1 | -5.90871E-03 | 3.02829E-03 | -3.92494E-04 | 1.68137E-05 | 1.41112E-06 | -1.21048E-07 | 2.37607E-09 |
| 3 | -1 | 0 | 8.06947E-03 | -1.03001E-03 | 7.98873E-05 | -3.21216E-06 | 5.0907E-08 | 0 |
| 4 | -1 | 0 | 1.00735E-02 | -2.14946E-03 | 2.10438E-04 | -1.05751E-05 | 2.15786E-07 | 0 |
| 6 | 0 | 0 | -4.32775E-03 | 8.95263E-03 | -1.30761E-02 | 9.06162E-03 | -2.53424E-03 | 0 |
| 7 | 0 | 0 | 1.51607E-04 | -6.0279E-04 | 1.38593E-03 | -6.23318E-04 | 6.59382E-05 | 0 |
| 11 | 0 | 0 | -2.27262E-03 | -1.56308E-04 | 8.3614E-05 | -6.18875E-06 | 1.32104E-07 | 0 |
| 12 | 0 | 0 | -2.26415E-02 | 5.66259E-03 | -8.7546E-04 | 7.77524E-05 | -2.62727E-06 | 0 |

| surface | A16 | A18 |
|---|---|---|
| 1 | -1.50121E-14 | -6.81051E-17 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.7 | mm | 0.051 | printed | TABLE-US-00026 or the text next to it |
| ih | image height of the chief ray, magnitude | 47.5 deg | 2.784 | mm | 0.0557 | printed | TABLE-US-00026 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
