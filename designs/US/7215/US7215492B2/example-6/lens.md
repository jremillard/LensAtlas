# Miniature camera lens, 4 elements, 4.62 mm, f/3.2

- lens: US7215492B2/example-6
- source: US7215492B2
- example: Example 6, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.62
- f_number: 3.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus, and mobile terminal provided with image pickup apparatus". It has 4 elements and 6
aspheric surfaces. The focal length is 4.62 mm at f/3.2.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop in the patent, stop |
| 2 | 2.149 | 0.78 | 1.58913 / 61.2 | 1 in the patent, element 1, asphere |
| 3 | 7.609 | 0.65 | air | 2 in the patent, asphere |
| 4 | -5.729 | 0.6 | 1.583 / 30 | 3 in the patent, element 2, asphere |
| 5 | 4.687 | 0.26 | air | 4 in the patent, conic |
| 6 | 15.498 | 2.1 | 1.5318 / 56 | 5 in the patent, element 3, conic |
| 7 | -0.808 | 0.1 | air | 6 in the patent, asphere |
| 8 | -108.526 | 0.7 | 1.583 / 30 | 7 in the patent, element 4, asphere |
| 9 | 0.846 | 1 | air | 8 in the patent, asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.1 | 9 in the patent |
| 11 | infinity | 0.192695 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 1.9569 | -1.5345E-02 | 2.8133E-03 | -1.0105E-02 | 0 | 0 |
| 3 | 45.533 | -1.0444E-03 | 4.024E-03 | 0 | 0 | 0 |
| 4 | 1.2936 | -7.0797E-02 | 4.5879E-03 | -6.3505E-03 | 0 | 0 |
| 5 | -21.825 | 0 | 0 | 0 | 0 | 0 |
| 6 | 50 | 0 | 0 | 0 | 0 | 0 |
| 7 | -3.2038 | -5.7612E-02 | 1.931E-02 | -4.146E-03 | 3.0081E-04 | 2.7275E-05 |
| 8 | -50 | -1.8414E-02 | 8.1939E-03 | -1.7858E-03 | 1.6382E-04 | -4.9007E-06 |
| 9 | -6.2408 | -2.8668E-02 | 7.735E-03 | -1.1599E-03 | 6.7365E-05 | -1.0856E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.62 | mm | 0.0185 | printed | TABLE-US-00016 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.19 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Image height 2.82 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
