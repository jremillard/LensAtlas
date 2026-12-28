# Miniature camera lens, 3 elements, 4.24 mm, f/3.02

- lens: US8570667B2/table-13
- source: US8570667B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.24
- f_number: 3.02
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for image
capture". It has 3 elements and 6 aspheric surfaces. The focal length is 4.24 mm at f/3.02, with a
half field of 37.9 degrees.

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
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.057 | air | stop |
| 2 | -36.0359 | 1.452 | 1.544 / 55.9 | element 1, asphere |
| 3 | -1.6106 | 0.887 | air | asphere |
| 4 | -0.50568 | 0.376 | 1.65 / 21.4 | element 2, asphere |
| 5 | -1.01741 | 0.1 | air | asphere |
| 6 | 2.25027 | 1.161 | 1.535 / 56.3 | element 3, asphere |
| 7 | -4.8579 | 1.4 | air | asphere |
| 8 | infinity | 0.4 | 1.517 / 64.2 |  |
| 9 | infinity | 1.532 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1 | -4.25627E-02 | -4.48181E-02 | 3.29407E-01 | -1.05283E+00 | 1.19598E+00 | -3.73472E-01 | 0 |
| 3 | -0.919965 | -1.71384E-02 | -1.98792E-02 | -7.94133E-03 | 2.91935E-02 | 4.02167E-02 | -7.72967E-02 | 2.85566E-02 |
| 4 | -1.72311 | -3.84307E-02 | 2.75338E-02 | 5.10348E-03 | 1.2585E-02 | -8.79619E-03 | -7.00534E-04 | 0 |
| 5 | -2.94595 | -1.987E-02 | 9.95096E-03 | -4.08192E-03 | 1.33015E-03 | 5.69771E-04 | -3.27449E-04 | 0 |
| 6 | -14.2975 | 1.1224E-02 | -9.05844E-04 | -3.10137E-04 | -9.41985E-05 | 2.28896E-05 | -2.79117E-06 | 0 |
| 7 | 0 | 4.55902E-02 | -3.59648E-03 | -9.05106E-05 | -1.80965E-04 | 4.11992E-05 | -2.45088E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.24 | mm | 0.017 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.05 | mm | 0.0244 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.18 | mm | 0.0174 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.05 | mm | 0.0244 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
