# Zoom lens, 18 elements, 12.3 mm, f/3.6

- lens: US7230772B2/table-2
- source: US7230772B2
- example: Table 2, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.3
- f_number: 3.6
- half_field_deg: 50.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Wide-angle zoom lens system". It has 18 elements
and 3 aspheric surfaces. The focal length is 12.3 mm at f/3.6, with a half field of 50.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 2.8 behind surface 15, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 676.746 | 2.47 | 1.7 / 56 | element 1 |
| 2 | -999.538 | 0.2 | air |  |
| 3 | 68.073 | 2 | 1.804 / 46.6 | element 2 |
| 4 | 17.7 | 6.59 | air |  |
| 5 | 34.828 | 2.2 | 1.52538 / 56.3 | element 3 |
| 6 | 17.5 | 11.8 | air | asphere |
| 7 | 398.061 | 0.2 | 1.52972 / 42.7 | element 4, asphere |
| 8 | 144.418 | 1.5 | 1.804 / 46.6 | element 5 |
| 9 | 21.015 | 4.33 | 1.73164 / 37.7 | element 6 |
| 10 | 125.867 | 28.26 | air |  |
| 11 | 48.55 | 1.2 | 1.84666 / 23.8 | element 7 |
| 12 | 17.18 | 3.33 | 1.54314 / 46.6 | element 8 |
| 13 | -50.922 | 4.07 | air |  |
| 14 | 25.804 | 2.99 | 1.56644 / 43.5 | element 9 |
| 15 | -48.378 | 3.06 | air |  |
| 16 | -77.703 | 2.02 | 1.80518 / 25.4 | element 10 |
| 17 | -17.168 | 1.1 | 1.804 / 46.6 | element 11 |
| 18 | 72.013 | 0.87 | air |  |
| 19 | -37.718 | 1.1 | 1.79602 / 37.5 | element 12 |
| 20 | 15.992 | 2.87 | 1.80518 / 25.4 | element 13 |
| 21 | -281.628 | 12.8 | air |  |
| 22 | 36.399 | 4.64 | 1.497 / 81.6 | element 14 |
| 23 | -22.55 | 0.1 | air |  |
| 24 | 330.366 | 5.42 | 1.48749 / 70.2 | element 15 |
| 25 | -15.07 | 1.2 | 1.835 / 29.6 | element 16 |
| 26 | 76.167 | 0.72 | air |  |
| 27 | 208.903 | 0.1 | 1.52972 / 42.7 | element 17, asphere |
| 28 | 208.903 | 4.29 | 1.48749 / 70.2 | element 18 |
| 29 | -21.727 | 37.891662 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -3.5769E-05 | -2.8693E-08 | -2.3015E-11 |
| 7 | 0 | 5.9084E-06 | 4.154E-08 | 1.5062E-10 |
| 27 | 0 | -2.2019E-05 | 8.2729E-10 | 1.7784E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.3 | mm | 0.051 | printed | lens table of Table 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.9 | mm | 0.152 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
