# Miniature camera lens, 5 elements, 3.172 mm, f/2.2

- lens: US11372213B2/embodiment-2
- source: US11372213B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.172
- f_number: 2.2
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including five lenses of +−+− refractive powers". It has 5 elements and 10 aspheric surfaces. The
focal length is 3.172 mm at f/2.2, with a half field of 38 degrees.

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
- Half field: 37.9995 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.098 | air | stop in the patent, stop |
| 2 | 1.473 | 0.464 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 8.436 | 0.042 | air | 2 in the patent, asphere |
| 4 | 4.642 | 0.241 | 1.651 / 21.49 | 3 in the patent, element 2, asphere |
| 5 | 2.749 | 0.302 | air | 4 in the patent, asphere |
| 6 | 3.986 | 0.325 | 1.651 / 21.49 | 5 in the patent, element 3, asphere |
| 7 | 2.462 | 0.143 | air | 6 in the patent, asphere |
| 8 | -6.655 | 0.792 | 1.5439 / 55.95 | 7 in the patent, element 4, asphere |
| 9 | -0.921 | 0.278 | air | 8 in the patent, asphere |
| 10 | 11.158 | 0.405 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | 0.934 | 0.43 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.405 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0806999 | -1.18139E-02 | -5.12626E-02 | -7.45325E-01 | 2.83689E+00 | -4.57885E+00 | 1.77612E+00 | 9.6521E-01 |
| 3 | -86.3849 | -5.84986E-01 | 1.27161E+00 | 1.65782E+00 | -1.30477E+01 | 1.9998E+01 | -1.03933E+01 | 8.90177E-01 |
| 4 | 12.3834 | -6.4679E-01 | 1.72407E+00 | 2.62777E+00 | -1.74132E+01 | 2.57302E+01 | -1.15974E+01 | -8.28581E-01 |
| 5 | 2.67483 | -2.84846E-01 | 5.13854E-01 | 3.66216E+00 | -1.45646E+01 | 2.1231E+01 | -1.12087E+01 | 2.51782E-01 |
| 6 | 0.999699 | -5.24335E-01 | 4.16128E-01 | -1.73417E+00 | 8.44124E+00 | -2.02801E+01 | 2.43445E+01 | -1.13781E+01 |
| 7 | 4.30932 | -3.63329E-01 | -1.63441E-01 | 8.70858E-01 | -1.14236E+00 | 4.07316E-01 | 4.13502E-01 | -3.16156E-01 |
| 8 | 12.7695 | 1.28999E-01 | -5.43216E-01 | 1.09455E+00 | -1.13765E+00 | 6.38138E-01 | -1.39899E-01 | -1.08097E-02 |
| 9 | -4.89947 | -3.27037E-01 | 5.17749E-01 | -7.89793E-01 | 9.59046E-01 | -7.19521E-01 | 3.11842E-01 | -5.8537E-02 |
| 10 | -35.8273 | -3.3136E-01 | 6.19761E-02 | 1.8879E-01 | -2.23255E-01 | 1.01876E-01 | -1.70225E-02 | 2.59219E-04 |
| 11 | -5.08263 | -2.31991E-01 | 1.7447E-01 | -9.31793E-02 | 3.12317E-02 | -6.37504E-03 | 7.18275E-04 | -3.39039E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.172 | mm | 0.0127 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.205 | mm | 0.0256 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.903 | mm | 0.0872 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.797 | mm | 0.0864 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.874 | mm | 0.015 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.932 | mm | 0.0155 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.9995 deg | 2.492 | mm | 0.0498 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
