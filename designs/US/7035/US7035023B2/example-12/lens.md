# Miniature camera lens, 3 elements, 4.5 mm, f/4

- lens: US7035023B2/example-12
- source: US7035023B2
- example: Example 12, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- f_number: 4
- half_field_deg: 35.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Canon Kabushiki Kaisha from the patent "Lens system". It has 3 elements
and 5 aspheric surfaces. The focal length is 4.5 mm at f/4, with a half field of 35.4 degrees.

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
- Half field: 35.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 2.733 | 1.45 | 1.58913 / 61.3 | element 1, asphere |
| 3 | -1.226 | 0.28 | air | asphere |
| 4 | -0.751 | 1 | 1.81474 / 37 | element 2, asphere |
| 5 | -3.664 | 0.37 | air | asphere |
| 6 | 1.995 | 1.4 | 1.58313 / 59.5 | element 3, asphere |
| 7 | 7.185 | 1.94 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.838274 | -2.08837E-02 | -4.02686E-02 | 4.48434E-02 | -1.14422E-01 |
| 3 | -4.05309 | -1.16605E-01 | -3.80119E-03 | -2.45288E-02 | 8.75563E-03 |
| 4 | -2.83282 | -7.95437E-02 | 7.11016E-02 | -1.04932E-01 | 5.29961E-02 |
| 5 | -4.48748 | 7.52732E-02 | -2.4779E-02 | 1.06064E-02 | -1.96689E-03 |
| 6 | -5.20297 | 7.025E-04 | 8.29486E-04 | -9.12678E-05 | 4.34274E-06 |
| 7 | -38.1764 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
