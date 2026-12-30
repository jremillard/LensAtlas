# Camera lens, 4 elements, 4.447 mm, f/3.5

- lens: US7817356B2/embodiment-5
- source: US7817356B2
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.447
- f_number: 3.5
- half_field_deg: 33.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SEIKO Precision Inc. from the patent "Imaging lens, and imaging apparatus and
mobile terminal apparatus using the same". It has 4 elements and 8 aspheric surfaces. The focal
length is 4.447 mm at f/3.5, with a half field of 33.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.044 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.249 | 0.819 | 1.53116 / 56 | 2 in the patent, element 1, asphere |
| 2 | -2.735 | 0.151 | air | 3 in the patent, asphere |
| 3 | -6.667 | 0.479 | 1.58547 / 30 | 4 in the patent, element 2, asphere |
| 4 | 3.408 | 0.703 | air | 5 in the patent, asphere |
| 5 | -3.176 | 0.727 | 1.53116 / 56 | 6 in the patent, element 3, asphere |
| 6 | -1.4 | 0.192 | air | 7 in the patent, asphere |
| 7 | 2.102 | 0.657 | 1.53116 / 30 | 8 in the patent, element 4, asphere |
| 8 | 1.131 | 1.005 | air | 9 in the patent, asphere |
| 9 | infinity | 0.21 | 1.5168 / 64 | 10 in the patent |
| 10 | infinity | 0.827 | air | 11 in the patent |
| 11 | infinity | -0.002633 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -6.931905784 | -2.2728129E-02 | 7.54404E-03 | -1.20882615E-01 | 1.90255382E-01 | -1.70569182E-01 |
| 2 | 1.685468226 | -6.2591768E-02 | 2.5905657E-02 | 7.932732E-03 | -3.2116234E-02 | 1.586222E-03 |
| 3 | -109.5858235 | -1.25032296E-01 | 1.17629109E-01 | -1.9028182E-02 | -1.0952473E-02 | 1.99426E-03 |
| 4 | -0.8464768 | -1.1942677E-02 | -6.390796E-03 | 2.4094875E-02 | -8.536555E-03 | -1.94419E-04 |
| 5 | 3.137785171 | 1.35900298E-01 | -5.6422518E-02 | 9.269688E-03 | 1.783958E-03 | -2.7557E-04 |
| 6 | -1.620331273 | 1.04272272E-01 | -3.7903127E-02 | 4.095903E-03 | 2.66103E-04 | 6.53813E-05 |
| 7 | -2.053674981 | -5.0474781E-02 | 6.059712E-03 | -4.01431E-04 | 1.32845E-05 | 6.5162E-07 |
| 8 | -4.089670435 | -2.517803E-02 | 2.405567E-03 | -1.81207E-04 | -3.49023E-06 | 1.7108E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.447 | mm | 0.0178 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
