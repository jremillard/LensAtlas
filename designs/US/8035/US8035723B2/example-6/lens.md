# Miniature camera lens, 5 elements, 4.93 mm

- lens: US8035723B2/example-6
- source: US8035723B2
- example: Example 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.93
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 5 elements and 9 aspheric surfaces. The focal length
is 4.93 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.23 | air | stop |
| 2 | 2.665 | 0.85 | 1.5447 / 56.2 | element 1 |
| 3 | -58.565 | 0.05 | air | asphere |
| 4 | 5.418 | 0.4 | 1.632 / 23.4 | element 2, asphere |
| 5 | 3.021 | 0.66 | air | asphere |
| 6 | 34.726 | 0.5 | 1.632 / 23.4 | element 3, asphere |
| 7 | 7.516 | 0.11 | air | asphere |
| 8 | -8.533 | 1.71 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -1.181 | 0.22 | air | asphere |
| 10 | 8.922 | 0.66 | 1.5447 / 56.2 | element 5, asphere |
| 11 | 1.215 | 0.6 | air | asphere |
| 12 | infinity | 0.15 | 1.5163 / 64.1 |  |
| 13 | infinity | 0.999867 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 19.27 | 6.9555E-03 | 1.5205E-03 | -3.941E-03 | -1.163E-03 | -3.8025E-04 | 4.51E-04 | -1.5763E-05 |
| 4 | 8.0889 | -3.184E-02 | 1.5405E-02 | -1.1624E-02 | 1.0547E-03 | -1.148E-03 | 0 | 0 |
| 5 | -7.9886 | -1.5359E-02 | 7.1172E-03 | -1.2256E-02 | 4.3282E-03 | -2.5095E-03 | 3.5186E-04 | 0 |
| 6 | -30 | -8.6169E-02 | -1.3295E-02 | -2.6623E-03 | 2.5559E-03 | 5.1722E-04 | 1.094E-04 | 0 |
| 7 | -30 | -3.9031E-02 | 8.263E-04 | 2.7459E-04 | 4.6098E-04 | 7.0396E-05 | -1.948E-05 | 0 |
| 8 | -29.314 | -3.8879E-03 | 3.4032E-03 | 1.3683E-04 | -1.3016E-04 | -1.27E-05 | 4.811E-06 | 0 |
| 9 | -3.3988 | -5.042E-02 | 1.2125E-02 | -2.4328E-03 | 4.3971E-04 | -9.18E-06 | 1.476E-06 | 0 |
| 10 | -5.0566 | -5.4533E-02 | 9.3922E-03 | -4.9089E-04 | 1.9221E-04 | 3.7826E-05 | -1.921E-06 | 0 |
| 11 | -5.4672 | -3.3453E-02 | 6.4837E-03 | -1.0105E-03 | 9.0814E-05 | -4.589E-06 | 1E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.93 | mm | 0.0197 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
