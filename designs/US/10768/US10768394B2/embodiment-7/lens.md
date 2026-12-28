# Infrared lens, 4 elements, 1.24 mm, f/2.8

- lens: US10768394B2/embodiment-7
- source: US10768394B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 1.24
- f_number: 2.8
- half_field_deg: 42.8
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 4
elements and 8 aspheric surfaces. The focal length is 1.24 mm at f/2.8, with a half field of 42.8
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
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.516 | 0.122 | 1.536 / 56.1 | element 1, asphere |
| 2 | -0.545 | -0.043 | air | asphere |
| 3 | infinity | 0.222 | air | stop |
| 4 | 37.61 | 0.326 | 1.535 / 56 | element 2, asphere |
| 5 | -38.608 | 0.247 | air | asphere |
| 6 | 1.212 | 0.761 | 1.535 / 56 | element 3, asphere |
| 7 | -0.495 | 0.291 | air | asphere |
| 8 | -0.265 | 0.45 | 1.634 / 20.4 | element 4, asphere |
| 9 | -0.473 | 0.332 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.3761 | 6.5989E-01 | -6.437E+00 | 1.4955E+02 | -1.0531E+03 | 0 | 0 | 0 |
| 2 | 1.6592 | 2.7647E+00 | 6.8964E+00 | 9.6189E+01 | 4.654E+02 | 0 | 0 | 0 |
| 4 | -99 | -1.6249E+00 | -8.8115E+00 | 1.3752E+02 | -1.4706E+03 | 5.0724E+03 | 0 | 0 |
| 5 | 99 | -2.6771E+00 | 3.8759E+00 | -5.7846E+01 | 4.7604E+02 | -2.0102E+03 | 3.1394E+03 | 0 |
| 6 | -2.8533 | -9.0858E-01 | -2.2636E+00 | 1.6018E+01 | -1.3028E+02 | 3.7396E+02 | -3.2618E+02 | 0 |
| 7 | -0.93807 | 1.4421E+00 | -5.6041E+00 | 1.13E+01 | -1.6558E+01 | 1.251E+01 | -9.3235E-02 | 0 |
| 8 | -2.0089 | -5.2268E-02 | -2.5868E+00 | 1.2805E+01 | -2.1913E+01 | 1.7169E+01 | -5.1966E+00 | 0 |
| 9 | -2.0885 | 6.5638E-02 | -1.0486E+00 | 2.5689E+00 | -1.4661E+00 | -2.5967E+00 | 4.0194E+00 | -1.5646E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.24 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 40.62 | mm | 0.325 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 35.65 | mm | 0.285 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.78 | mm | 0.00624 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.9 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
- **Doubtful value** `f_element1` (calculated 38.6552): nearly afocal meniscus, radius rounding
  (38.66 vs 40.62).
