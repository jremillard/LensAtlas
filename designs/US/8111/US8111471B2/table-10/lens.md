# Miniature camera lens, 3 elements, 2.63 mm

- lens: US8111471B2/table-10
- source: US8111471B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.63
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Imaging lens, imaging device,
and portable terminal". It has 3 elements and 5 aspheric surfaces. The focal length is 2.63 mm.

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
| 1 | 1.588 | 0.129 | 1.514 / 58.1 | element 1, asphere |
| 2 | infinity | 0.35 | 1.6492 / 29.9 |  |
| 3 | infinity | 0.653 | air |  |
| 4 | -2.128 | 0.615 | 1.5264 / 53.8 | element 2, asphere |
| 5 | -1.452 | 0.22 | air | asphere |
| 6 | 1.709 | 0.655 | 1.632 / 23.4 | element 3, asphere |
| 7 | 0.975 | 0.315 | air | asphere |
| 8 | infinity | 0.2 | 1.5163 / 64.1 |  |
| 9 | infinity | 0.375228 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.1093 | -3.106E-02 | -3.024E-01 | 1.2068E+00 | -2.0477E+00 | 0 | 0 |
| 4 | 0.10718 | -9.6415E-02 | 2.9813E-01 | -3.3435E+00 | 1.2216E+01 | -1.6594E+01 | 8.0932E+00 |
| 5 | 0.12791 | -4.7181E-01 | 6.8687E-01 | -6.5126E-01 | 2.4875E-01 | 7.4613E-01 | -5.0937E-01 |
| 6 | -0.38681 | -7.4016E-01 | 1.6989E-01 | 3.7055E-01 | -3.3587E-01 | 7.6047E-02 | 0 |
| 7 | -2.9508 | -3.5149E-01 | 2.3721E-01 | -1.0953E-01 | 2.7644E-02 | -3.0214E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.63 | mm | 0.0105 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.37 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
