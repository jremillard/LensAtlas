# Infrared lens, 4 elements, 1.66 mm, f/2.8

- lens: US10768394B2/embodiment-8
- source: US10768394B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 1.66
- f_number: 2.8
- half_field_deg: 42.6
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 4
elements and 8 aspheric surfaces. The focal length is 1.66 mm at f/2.8, with a half field of 42.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.123 | air | stop |
| 2 | -0.673 | 0.248 | 1.536 / 56.1 | element 1, asphere |
| 3 | -0.709 | 0.033 | air | asphere |
| 4 | -9.102 | 0.48 | 1.535 / 56 | element 2, asphere |
| 5 | -5.701 | 0.41 | air | asphere |
| 6 | 1.976 | 0.935 | 1.535 / 56 | element 3, asphere |
| 7 | -0.735 | 0.361 | air | asphere |
| 8 | -0.386 | 0.573 | 1.634 / 20.4 | element 4, asphere |
| 9 | -0.668 | 0.687 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.5733 | 8.9419E-01 | -7.617E+00 | 9.3082E+01 | -4.0173E+02 | 0 | 0 | 0 |
| 3 | 0.46718 | 1.113E+00 | 8.0609E-01 | 1.4739E+01 | -1.8985E+01 | 0 | 0 | 0 |
| 4 | 51.118 | -1.2375E+00 | 3.8213E+00 | -2.3031E+01 | 8.3471E+01 | -9.2333E+01 | 0 | 0 |
| 5 | -3.9143 | -1.5365E+00 | 2.8499E+00 | -1.1785E+01 | 3.5627E+01 | -6.3672E+01 | 4.7213E+01 | 0 |
| 6 | -11.099 | -4.2057E-01 | 1.4388E-01 | -1.6438E+00 | 1.6975E+00 | 9.1417E-01 | -1.0267E+00 | 0 |
| 7 | -0.85594 | 4.4052E-01 | -9.7826E-01 | 8.4167E-01 | -1.9725E-01 | -2.9976E-01 | 2.3869E-01 | 0 |
| 8 | -2.0641 | -2.1988E-02 | -5.6397E-01 | 1.4949E+00 | -1.3949E+00 | 6.0703E-01 | -1.0351E-01 | 0 |
| 9 | -2.2303 | 9.2279E-02 | -4.123E-01 | 6.009E-01 | -4.4888E-01 | 1.7762E-01 | -3.2011E-02 | 1.4948E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.66 | mm | 0.00664 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 17.33 | mm | 0.139 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 27.18 | mm | 0.217 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.14 | mm | 0.00912 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.72 | mm | 0.0538 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
- **Doubtful value** `f_element1` (calculated 17.6136): weak meniscus, radius rounding (17.61 vs
  17.33).
- **Doubtful value** `f_element4` (calculated -6.81546): radius rounding (-6.82 vs -6.72).
