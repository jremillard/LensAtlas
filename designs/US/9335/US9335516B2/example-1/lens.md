# Miniature camera lens, 5 elements, 4.007 mm

- lens: US9335516B2/example-1
- source: US9335516B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.007
- f_number: 2.55
- half_field_deg: 36.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging device
provided with the same". It has 5 elements and 10 aspheric surfaces. The focal length is 4.007 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | infinity | -0.24 | air | stop in the patent, stop |
| 3 | 1.20078 | 0.6 | 1.544 / 55.9 | 2 in the patent, element 1, asphere |
| 4 | 14.70467 | 0.065 | air | 3 in the patent, asphere |
| 5 | -11.3648 | 0.293 | 1.632 / 23.4 | 4 in the patent, element 2, asphere |
| 6 | 3.48146 | 0.28 | air | 5 in the patent, asphere |
| 7 | -10.00069 | 0.3 | 1.632 / 23.4 | 6 in the patent, element 3, asphere |
| 8 | -6.71454 | 0.58 | air | 7 in the patent, asphere |
| 9 | -2.21997 | 0.423 | 1.544 / 55.9 | 8 in the patent, element 4, asphere |
| 10 | -1.20934 | 0.25 | air | 9 in the patent, asphere |
| 11 | -66.71067 | 0.497 | 1.544 / 55.9 | 10 in the patent, element 5, asphere |
| 12 | 1.44624 | 0.3 | air | 11 in the patent, asphere |
| 13 | infinity | 0.25 | 1.517 / 64.2 | 12 in the patent |
| 14 | infinity | 0.477 | air | 13 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -4.0398205 | 2.8123464E-01 | -4.472701E-02 | -2.0373113E-01 | 7.575986E-01 | -9.7994474E-01 | 5.8829212E-01 |
| 4 | -11.238544 | 3.0173843E-02 | -6.0410514E-02 | 4.8982837E-01 | -6.2076792E-01 | -6.6940177E-01 | 1.9123917E+00 |
| 5 | 8.9999999 | 8.8527938E-02 | -2.142495E-01 | 1.3345688E+00 | -4.0585947E+00 | 5.780972E+00 | -2.7985604E+00 |
| 6 | 8.999991 | 3.9010611E-02 | 5.6482622E-01 | -2.3096596E+00 | 6.1177885E+00 | -8.8570822E+00 | 5.9275059E+00 |
| 7 | 8.9999998 | -1.087011E-01 | -5.7704049E-02 | 2.1333147E-01 | -9.238973E-01 | 1.6733475E+00 | -1.4260978E+00 |
| 8 | 9.000009 | -3.0962616E-02 | -2.2876687E-01 | 5.758703E-01 | -7.6825828E-01 | 5.0293816E-01 | -1.2175845E-01 |
| 9 | 2.0117596 | 3.9554427E-02 | -9.34314E-02 | -3.1016047E-01 | 5.9219638E-01 | -3.8753059E-01 | 9.8871445E-02 |
| 10 | -8.2546848 | -2.0224009E-01 | 2.5122519E-01 | -4.983551E-01 | 4.5557641E-01 | -1.7661549E-01 | 2.4680257E-02 |
| 11 | -20.999997 | -1.004043E-01 | -3.7213676E-03 | 2.7156971E-02 | -9.9388075E-03 | 1.4893791E-03 | -8.4045492E-05 |
| 12 | -13.363927 | -7.4387761E-02 | 2.7857575E-02 | -8.85334E-03 | 1.2848647E-03 | -5.5218459E-05 | -1.5012385E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.007 | mm | 0.016 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.942 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: radii, thicknesses.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
