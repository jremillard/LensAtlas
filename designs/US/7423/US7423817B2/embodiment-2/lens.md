# Miniature camera lens, 3 elements, 4.95 mm, f/2.85

- lens: US7423817B2/embodiment-2
- source: US7423817B2
- example: Numerical embodiment 2, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.95
- f_number: 2.85
- half_field_deg: 31.325
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens for mobile phones by Sony Corporation from the patent "Image pickup lens and image
pickup device". It has 3 elements with 6 aspheric surfaces and a cover glass. The focal length is
4.95 mm at f/2.85, with a half field of 31.325 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.325 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.98177 | 1.077541 | 1.58313 / 59.9 | element 1, asphere |
| 2 | 5.29359 | 0.40946 | air | asphere |
| 3 | infinity | 0.837823 | air | stop |
| 4 | -1.11735 | 0.59787 | 1.82114 / 24.06 | element 2, asphere |
| 5 | -1.88183 | 0.1 | air | asphere |
| 6 | 3.59525 | 1.395897 | 1.76802 / 49.24 | element 3, asphere |
| 7 | -182.862 | 1.978676 | air | asphere |
| 8 | infinity | 0.3 | 1.56883 / 56.0 | cover glass |
| 9 | infinity | 0.01897897 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.970328 | 1.51053E-02 | 2.73046E-03 | 9.9866E-06 | -4.76089E-05 |
| 2 | 2.682678 | -7.01473E-03 | -1.21862E-03 | -1.55074E-03 | 9.44552E-04 |
| 4 | -1.50085 | -6.97111E-04 | -1.84489E-01 | 1.85819E-01 | -9.96023E-02 |
| 5 | -4.182068 | -9.66697E-02 | 1.40262E-02 | 9.1299E-03 | -2.391E-03 |
| 6 | -25.85705 | -2.56731E-02 | 5.47766E-03 | -4.40708E-04 | 4.74186E-06 |
| 7 | -2.26e+27 | -1.4238E-02 | -2.1053E-03 | 5.23609E-04 | -3.25722E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.95 | mm | 0.0198 | printed | lens table of Numerical embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The coefficients A1, A2, A3 and so on of the patent belong to r^4, r^6, r^8 and so on.
- The table does not print the distance from the cover glass to the image.
- The Abbe number of the third lens is printed without its point, 4924.
- The table was read by an AI from the text of the patent and traced before it was taken.
