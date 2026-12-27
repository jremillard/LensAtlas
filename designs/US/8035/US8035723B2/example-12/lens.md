# Miniature camera lens, 5 elements, 5.03 mm

- lens: US8035723B2/example-12
- source: US8035723B2
- example: Example 12, TABLE-US-00023 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.03
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 5 elements and 7 aspheric surfaces. The focal length
is 5.03 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 2.076 | 0.74 | 1.6226 / 58.2 | element 1 |
| 3 | 9.861 | 0.08 | air | asphere |
| 4 | infinity | 0.07 | air | stop |
| 5 | 3.58 | 0.32 | 2.0017 / 19.3 | element 2, asphere |
| 6 | 2.302 | 0.49 | air | asphere |
| 7 | -4.977 | 0.68 | 1.5447 / 56.2 | element 3, asphere |
| 8 | -2.512 | 0.76 | air | asphere |
| 9 | -2.866 | 0.87 | 1.5447 / 56.2 | element 4, asphere |
| 10 | -1.15 | 0.32 | air | asphere |
| 11 | -2.863 | 0.45 | 1.5447 / 56.2 | element 5 |
| 12 | 2.052 | 0.6 | air |  |
| 13 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 14 | infinity | 0.369845 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -30 | -1.9978E-02 | 3.5103E-02 | -2.9652E-02 | 0 | -1.47E-03 | -4.2152E-03 |
| 5 | -10.189 | -2.1921E-02 | 4.4111E-02 | -4.9675E-02 | 4.132E-02 | -1.442E-02 | -7.0668E-03 |
| 6 | -2.9336 | 6.8393E-04 | 3.991E-02 | -2.0513E-02 | 1.1484E-02 | 8.0308E-03 | -1.2193E-02 |
| 7 | 16.24 | -2.4158E-02 | 9.0376E-03 | 2.9408E-03 | 9.3887E-03 | 3.9989E-03 | 2.5658E-03 |
| 8 | 0.83881 | -1.9966E-02 | 0 | -5.6282E-03 | 2.5793E-03 | -5.5828E-06 | 4.6892E-04 |
| 9 | 0.064207 | -4.0683E-02 | 2.3565E-02 | -4.8901E-03 | -4.4936E-04 | 5.5284E-04 | -8.4814E-05 |
| 10 | -3.2016 | -4.9758E-02 | 1.4552E-02 | -1.4208E-03 | 2.5295E-04 | -2.8664E-05 | -1.0014E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.03 | mm | 0.0201 | printed | TABLE-US-00023 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.37 | mm | 0.006 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
