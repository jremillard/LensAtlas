# Miniature camera lens, 5 elements

- lens: US9158095B2/example-5
- source: US9158095B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: 33.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SONY CORPORATION from the patent "Optical unit and imaging apparatus". It
has 5 elements and 6 aspheric surfaces. The patent prints no focal length; the table gives 3.719 mm, with a half field of 33.6
degrees.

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
- Half field: 33.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.336 | 0.755 | 1.51 / 57.3 | element 1, asphere |
| 2 | -6.356 | 0.04 | 1.6 / 30 | element 2 |
| 3 | infinity | 0.5 | 1.53 / 55 |  |
| 4 | infinity | 0.05 | 1.6 / 30 | element 3 |
| 5 | 4.313 | 0.576 | air | asphere |
| 6 | 162.056 | 1.08 | 1.69 / 31.3 | element 4, asphere |
| 7 | -3.294 | 0.408 | air | asphere |
| 8 | -1.46 | 0.6 | 1.59 / 30 | element 5, asphere |
| 9 | 11.839 | 0.3 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.197 | -1.59E-02 | -4.28E-03 | -1.7E-03 | -5.54E-03 |
| 5 | 6.623 | 5.89E-02 | -2.67E-04 | 1.04E-01 | -2.05E-02 |
| 6 | -10 | -3.82E-02 | -1.64E-02 | -9.24E-03 | -7.23E-03 |
| 7 | 3.191 | 1.14E-02 | -3.44E-02 | 1.63E-02 | -3.01E-03 |
| 8 | -0.776 | -2.34E-02 | -6.09E-02 | 5.48E-02 | -1.19E-02 |
| 9 | -10 | -5.36E-02 | -4.61E-03 | 3.97E-03 | -5.39E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.3 | mm | 0.074 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 3.719 mm follows from the table.
