# Miniature camera lens, 3 elements, 3.56 mm

- lens: US7196855B2/example-1
- source: US7196855B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.56
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Corporation from the patent "Image-capturing lens, image-capturing
device and image capturing unit". It has 3 elements and 6 aspheric surfaces. The focal length is
3.56 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.052 | 1.24 | 1.5304 / 56 | element 1, asphere |
| 2 | -2.078 | 0.41 | air | asphere |
| 3 | -0.892 | 0.82 | 1.583 / 30 | element 2, asphere |
| 4 | -2.639 | 0.2 | air | asphere |
| 5 | 1.28 | 1 | 1.5304 / 56 | element 3, asphere |
| 6 | 2.15 | 1.617449 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.6816 | -1.0491E-02 | -3.5682E-02 | 2.3898E-02 | -3.9391E-02 | 0 |
| 2 | 1.1166 | 1.6224E-02 | 1.9824E-02 | -5.5354E-02 | 1.7107E-02 | 0 |
| 3 | -3.2715 | -2.7322E-02 | 7.3636E-02 | -5.9771E-02 | -7.7937E-03 | 1.5014E-02 |
| 4 | -1.1677 | 3.5006E-02 | 1.5424E-02 | -2.1565E-03 | -2.6532E-03 | 1.1001E-03 |
| 5 | -3.847 | 1.4719E-02 | -1.2455E-02 | 9.7271E-04 | -1.1216E-04 | 4.4541E-06 |
| 6 | -1.2236 | -2.3884E-02 | 5.3684E-04 | -3.213E-03 | 9.0104E-04 | -7.7247E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.56 | mm | 0.0142 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.617 | mm | 0.00647 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
