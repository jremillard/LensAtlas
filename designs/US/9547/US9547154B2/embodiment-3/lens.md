# Miniature camera lens, 4 elements, 2.354 mm, f/1.8

- lens: US9547154B2/embodiment-3
- source: US9547154B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.354
- f_number: 1.8
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 2.354 mm at
f/1.8, with a half field of 44 degrees.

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
- Half field: 44.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop |
| 2 | 1.986765609 | 0.68 | 1.544 / 56.09 | element 1, asphere |
| 3 | -13.40015807 | 0.001 | air | asphere |
| 4 | infinity | 0.241 | air |  |
| 5 | -13.01452693 | 0.215 | 1.642 / 22.46 | element 2, asphere |
| 6 | 14.18207262 | 0.161 | air | asphere |
| 7 | -0.8587634 | 0.489 | 1.544 / 56.09 | element 3, asphere |
| 8 | -0.636720641 | 0.025 | air | asphere |
| 9 | 1.326929379 | 0.505 | 1.544 / 56.09 | element 4, asphere |
| 10 | 0.810330303 | 0.328 | air | asphere |
| 11 | infinity | 0.2 | 1.517 / 64.13 |  |
| 12 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -21.69835 | 3.443483E-01 | -1.379554E+00 | 5.339244E+00 | -1.6528E+01 | 2.928238E+01 | -2.269702E+00 | 0 |
| 3 | -1.0231 | -4.339406E-01 | 7.417974E-01 | -4.2634E+00 | 1.105245E+01 | -1.397816E+01 | 6.365437E+00 | 0 |
| 5 | -0.7599347 | -1.074319E+00 | 2.091521E+00 | -1.998596E+01 | 6.734218E+01 | -9.254723E+01 | 4.572555E+01 | 0 |
| 6 | -89.04065 | -3.676701E-01 | 9.884165E-01 | -4.427655E+00 | 8.030609E+00 | -6.142826E+00 | 1.623563E+00 | 0 |
| 7 | -0.3275003 | 8.314431E-01 | 1.11126E+00 | -4.256519E+00 | 1.956255E+00 | 6.657354E+00 | -8.68168E+00 | 3.135416E+00 |
| 8 | -3.322399 | -4.715007E-01 | -4.325835E-01 | 9.872267E+00 | -4.496641E+01 | 1.122459E+02 | -1.664824E+02 | 1.458519E+02 |
| 9 | -0.234843 | -2.458901E-01 | -1.216824E-01 | 2.401647E-01 | -3.358441E-02 | -3.586247E-01 | 4.858174E-01 | -2.949679E-01 |
| 10 | -6.195413 | -5.171263E-03 | -1.343401E-01 | 1.477699E-01 | -6.426788E-02 | -1.849741E-02 | 3.434063E-02 | -1.600035E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -6.931591E+01 | 1.370263E+01 |
| 9 | 8.884417E-02 | -1.08012E-02 |
| 10 | 3.377881E-03 | -2.772887E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.3542 | mm | 0.00942 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.22 | mm | 0.0258 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.447 | mm | 0.0836 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.537 | mm | 0.0203 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.823 | mm | 0.0466 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.0 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element2` (calculated -10.5385): the patent's element focal lengths are
  computed at its 555 nm reference wavelength, while the listed indices/Abbe numbers look like
  d-line values; the high-dispersion 1.642 element differs by about 0.9%.
- The focus on the axis is not sharp with the printed numbers and F-number. It gets sharp with A14
  of surface 2 ten times as large, so that term may be misprinted. The table has it as printed.
