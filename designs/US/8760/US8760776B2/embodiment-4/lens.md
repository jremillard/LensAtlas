# Miniature camera lens, 4 elements, 1.83 mm, f/2.45

- lens: US8760776B2/embodiment-4
- source: US8760776B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.83
- f_number: 2.45
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly having four lenses". It has 4 elements and 8 aspheric surfaces. The focal length is 1.83 mm
at f/2.45, with a half field of 35 degrees.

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
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop |
| 2 | 0.67556 | 0.327 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.39215 | 0.098 | air | asphere |
| 4 | -40 | 0.2 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.42454 | 0.157 | air | asphere |
| 6 | -2.06785 | 0.394 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.436344 | 0.03 | air | asphere |
| 8 | 100 | 0.241 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.50164 | 0.3 | air | asphere |
| 10 | infinity | 0.2 | 1.516 / 64.1 |  |
| 11 | infinity | 0.265 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.195359 | 1.74463E-01 | -3.661E-01 | 9.21362E+00 | -3.49369E+01 | 0 | 0 | 0 |
| 3 | 1 | -3.41721E-01 | -5.34234E+00 | 3.33862E+01 | -1.90221E+02 | 0 | 0 | 0 |
| 4 | 1 | -1.39292E+00 | -4.02621E+00 | -8.11548E+00 | 1.85191E+02 | -8.50386E+02 | 0 | 0 |
| 5 | 26.2318 | -5.36433E-01 | -3.11531E+00 | 9.04273E+00 | 0 | 0 | 0 | 0 |
| 6 | 17.8303 | 8.8075E-01 | -1.94771E+00 | 3.19953E+01 | -3.52837E+02 | 1.70484E+03 | -4.09604E+03 | 3.03122E+03 |
| 7 | -4.42633 | -3.06712E-01 | 2.01491E+00 | 1.10894E+01 | -3.08732E+01 | -6.76515E+01 | 2.62655E+02 | -2.13684E+02 |
| 8 | -90 | -7.00131E-01 | 1.43114E+00 | 2.13089E+00 | -9.74126E+00 | 1.27912E+01 | -7.60949E+00 | 1.7426E+00 |
| 9 | -8.48348 | -8.63003E-01 | 1.82291E+00 | -2.97113E+00 | 2.87938E+00 | -1.33135E+00 | 2.06728E-01 | 6.53368E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.83 | mm | 0.00732 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.62 | mm | 0.013 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.6 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.94 | mm | 0.00752 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.93 | mm | 0.00744 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
