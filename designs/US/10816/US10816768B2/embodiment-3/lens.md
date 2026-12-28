# Miniature camera lens, 6 elements, 3.659 mm, f/2.2

- lens: US10816768B2/embodiment-3
- source: US10816768B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.659
- f_number: 2.2
- half_field_deg: 39.23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.659 mm at f/2.2, with a half field of
39.23 degrees.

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
- Half field: 39.235 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.872 | 0.22 | 1.959 / 17.471 | 1 in the patent, element 1, asphere |
| 3 | 1.45 | 0.035 | air | 2 in the patent, asphere |
| 4 | 1.315 | 0.504 | 1.545 / 55.987 | 3 in the patent, element 2, asphere |
| 5 | 5.183 | 0.171 | air | 4 in the patent, asphere |
| 6 | 2.396 | 0.258 | 1.64 / 23.529 | 5 in the patent, element 3, asphere |
| 7 | 2.316 | 0.302 | air | 6 in the patent, asphere |
| 8 | -7.098 | 0.48 | 1.535 / 56.093 | 7 in the patent, element 4, asphere |
| 9 | -2.234 | 0.397 | air | 8 in the patent, asphere |
| 10 | -0.895 | 0.259 | 1.661 / 20.373 | 9 in the patent, element 5, asphere |
| 11 | -1.089 | 0.035 | air | 10 in the patent, asphere |
| 12 | 1.704 | 0.87 | 1.535 / 56.093 | 11 in the patent, element 6, asphere |
| 13 | 1.168 | 0.863 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.29926 | -1.0737E-01 | 4.2663E-02 | -3.416E-02 | -2.374E-02 | 9.9393E-03 | 1.0238E-01 | -8.5313E-02 |
| 3 | -3.4397 | -1.6722E-01 | 1.7831E-01 | -8.946E-03 | -2.4391E-01 | 1.0163E-01 | 3.9749E-01 | -3.493E-01 |
| 4 | 0.59767 | -3.1671E-01 | 3.1728E-01 | -1.7934E-01 | -1.3113E-01 | 1.1633E-01 | 1.4032E-01 | -1.731E-01 |
| 5 | -80.848 | -3.5241E-02 | 4.8493E-03 | -5.7865E-02 | -2.2832E-02 | 9.4383E-02 | 1.3255E-02 | -2.1632E-02 |
| 6 | -3.2504 | -1.9151E-01 | -2.4634E-02 | -8.6554E-02 | 6.375E-02 | 9.7987E-02 | -4.584E-02 | 2.6509E-02 |
| 7 | -1.3051 | -9.5059E-02 | -6.9475E-02 | 5.7711E-02 | 8.0503E-02 | -5.601E-02 | -7.8408E-02 | 1.0073E-01 |
| 8 | 0 | -8.789E-02 | 1.6925E-03 | 2.6384E-02 | 1.8392E-03 | -3.1635E-03 | -5.6136E-03 | -1.883E-02 |
| 9 | 2.4423 | -1.0071E-01 | 4.9725E-02 | 1.6108E-02 | 3.5866E-03 | 5.8441E-03 | 3.1099E-03 | -1.6411E-03 |
| 10 | -4.3849 | -8.4706E-02 | 8.9808E-03 | 2.3944E-03 | -3.2177E-03 | -2.8273E-03 | -6.7721E-04 | 1.3573E-03 |
| 11 | -3.2942 | 1.2204E-02 | -2.5793E-02 | 3.8932E-04 | 9.5083E-04 | 2.1919E-04 | 8.9556E-05 | -3.7442E-05 |
| 12 | -12.467 | -1.0224E-01 | 1.624E-02 | 1.5538E-04 | -3.8871E-05 | 1.3945E-05 | -2.4858E-06 | -5.5274E-07 |
| 13 | -5.5322 | -4.3583E-02 | 8.432E-03 | -1.203E-03 | 5.591E-05 | -2.8237E-06 | 3.3053E-07 | 4.219E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.659 | mm | 0.0146 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.235 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
