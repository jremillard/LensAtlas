# Wide-angle lens, 6 elements, 2.69 mm, f/1.82

- lens: US10739560B2/example-2
- source: US10739560B2
- example: Example 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.69
- f_number: 1.82
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and 12
aspheric surfaces. The focal length is 2.69 mm at f/1.82, with a half field of 50 degrees.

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
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4766 | 1.6142 / 25.577 | element 1, asphere |
| 2 | -5.9956 | 0.02 | air | asphere |
| 3 | 1.3052 | 0.25 | 1.6607 / 20.365 | element 2, asphere |
| 4 | 0.9812 | 0.2541 | air | asphere |
| 5 | infinity | 0.0723 | air | stop |
| 6 | 3.4491 | 0.6337 | 1.5348 / 55.664 | element 3, asphere |
| 7 | -1.8585 | 0.3975 | air | asphere |
| 8 | -1.0736 | 0.3 | 1.6607 / 20.365 | element 4, asphere |
| 9 | -2.0263 | 0.0202 | air | asphere |
| 10 | -1.2985 | 0.3791 | 1.5443 / 55.865 | element 5, asphere |
| 11 | -1.4836 | 0.02 | air | asphere |
| 12 | 1.0082 | 0.8803 | 1.5348 / 55.664 | element 6, asphere |
| 13 | 1.2991 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.198 |  |
| 15 | infinity | 0.6087 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 1.432259E-01 | -1.211465E-01 | 1.379664E-01 | -1.146546E-01 | 6.153994E-02 | -1.798073E-02 | 2.102694E-03 |
| 2 | -1 | 3.347359E-01 | -5.383549E-01 | 8.140234E-01 | -8.981354E-01 | 6.590858E-01 | -2.85658E-01 | 5.431178E-02 |
| 3 | 0 | -2.462888E-01 | 2.477404E-01 | -1.48375E+00 | 3.557731E+00 | -4.626762E+00 | 3.253411E+00 | -9.439993E-01 |
| 4 | 0 | -6.479659E-01 | 1.831641E+00 | -8.919506E+00 | 2.855813E+01 | -5.386613E+01 | 5.308414E+01 | -1.834716E+01 |
| 6 | 0 | -1.322072E-02 | -1.46835E-01 | 9.895538E-01 | -5.773549E+00 | 1.571873E+01 | -2.166088E+01 | 1.232131E+01 |
| 7 | 0.6586469 | -1.806816E-01 | 2.835688E-01 | -1.671818E+00 | 4.52165E+00 | -7.306848E+00 | 6.116149E+00 | -1.941399E+00 |
| 8 | 0 | -8.379216E-01 | 2.659732E+00 | -5.943567E+00 | 9.826717E+00 | -8.956667E+00 | 4.30854E+00 | -8.792719E-01 |
| 9 | -12.99367 | -9.04288E-01 | 2.958174E+00 | -6.929414E+00 | 9.493128E+00 | -7.319193E+00 | 3.061849E+00 | -5.492515E-01 |
| 10 | 0 | 9.533473E-01 | -1.479618E+00 | 1.663691E+00 | -1.514714E+00 | 9.62016E-01 | -3.480073E-01 | 5.842055E-02 |
| 11 | 0 | -1.865154E-02 | 2.458213E-01 | 1.979642E-01 | -7.831807E-01 | 7.078698E-01 | -2.717305E-01 | 3.943808E-02 |
| 12 | -8.268465 | -1.692933E-01 | 9.944472E-02 | -4.301596E-02 | 1.368863E-02 | -2.794975E-03 | 3.179394E-04 | -1.5116E-05 |
| 13 | -0.7602346 | -2.719961E-01 | 1.247516E-01 | -4.762595E-02 | 1.1999E-02 | -1.907234E-03 | 1.722042E-04 | -6.801414E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.69 | mm | 0.0108 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.0 deg | 3.26 | mm | 0.0652 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
