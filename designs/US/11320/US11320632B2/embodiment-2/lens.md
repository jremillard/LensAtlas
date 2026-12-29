# Miniature camera lens, 7 elements, 4.31 mm

- lens: US11320632B2/embodiment-2
- source: US11320632B2
- example: Embodiment 2, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.31
- f_number: 1.57
- half_field_deg: 38.25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system and mobile electronic device". It has 7 elements and 14 aspheric surfaces. The focal length
is 4.31 mm, with a half field of 38.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8308 | 0.7752 | 1.544 / 56.1 | element 1, asphere |
| 2 | 6.2824 | 0.0847 | air | asphere |
| 3 | 6.861 | 0.2 | 1.661 / 20.4 | element 2, asphere |
| 4 | 3.258 | 0.1828 | air | asphere |
| 5 | 3.2915 | 0.3477 | 1.544 / 56.1 | element 3, asphere |
| 6 | 3.5544 | 0.0538 | air | asphere |
| 7 | 2.8234 | 0.23 | 1.544 / 56.1 | element 4, asphere |
| 8 | 5.1757 | 0.4972 | air | asphere |
| 9 | -1000 | 0.3274 | 1.65 / 21.5 | element 5, asphere |
| 10 | -1000 | 0.166 | air | asphere |
| 11 | 1000 | 0.58 | 1.614 / 26 | element 6, asphere |
| 12 | -1000 | 0.1257 | air | asphere |
| 13 | 1.821 | 0.575 | 1.537 / 55.7 | element 7, asphere |
| 14 | 1.2228 | 0.2594 | air | asphere |
| 15 | infinity | 0.11 | 1.518 / 64.2 |  |
| 16 | infinity | 0.6413 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.656 | 1.7E-02 | 6.1E-02 | -1.91E-01 | 3.45E-01 | -3.91E-01 | 2.76E-01 | -1.18E-01 |
| 2 | -29.549 | 2.4E-02 | -1.75E-01 | 2.27E-01 | -1.4E-01 | 1.3E-02 | 3.9E-02 | -2.8E-02 |
| 3 | -31.058 | 2.9E-02 | -2.35E-01 | 2.36E-01 | 1.78E-01 | -6.2E-01 | 6.43E-01 | -3.46E-01 |
| 4 | 4.285 | 5E-03 | -1.64E-01 | 3.6E-02 | 6.43E-01 | -1.605E+00 | 2.015E+00 | -1.469E+00 |
| 5 | -11.842 | 1.3E-02 | 9.4E-02 | -7.91E-01 | 2.3E+00 | -4.209E+00 | 4.814E+00 | -3.282E+00 |
| 6 | -43.654 | -8.2E-02 | 3.24E-01 | -1.289E+00 | 3.146E+00 | -5.876E+00 | 7.418E+00 | -5.593E+00 |
| 7 | -0.42 | -2.23E-01 | 5.89E-01 | -1.974E+00 | 5.123E+00 | -9.881E+00 | 1.2421E+01 | -9.265E+00 |
| 8 | -2.376 | -2.9E-02 | -6.4E-02 | 4.29E-01 | -1.093E+00 | 1.409E+00 | -1.004E+00 | 4.04E-01 |
| 9 | 0 | 1.07E-01 | -1.122E+00 | 3.496E+00 | -6.753E+00 | 8.525E+00 | -7.072E+00 | 3.709E+00 |
| 10 | 0 | 3.97E-01 | -1.761E+00 | 3.408E+00 | -4.196E+00 | 3.399E+00 | -1.796E+00 | 5.94E-01 |
| 11 | 0 | 6.23E-01 | -1.6E+00 | 2.343E+00 | -2.377E+00 | 1.623E+00 | -7.24E-01 | 2.01E-01 |
| 12 | 0 | 2.2E-01 | -2.72E-01 | 1.68E-01 | -7.2E-02 | 2.3E-02 | -5E-03 | 1E-03 |
| 13 | -10.608 | -1.98E-01 | 7.7E-02 | -1.2E-02 | 0 | 0 | 0 | 0 |
| 14 | -6.924 | -1.02E-01 | 2.9E-02 | -5E-03 | 0 | 0 | 0 | 0 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 2.8E-02 | -3E-03 |
| 2 | 8E-03 | -1E-03 |
| 3 | 9.7E-02 | -1.1E-02 |
| 4 | 5.92E-01 | -1.02E-01 |
| 5 | 1.228E+00 | -1.95E-01 |
| 6 | 2.264E+00 | -3.8E-01 |
| 7 | 3.709E+00 | -6.15E-01 |
| 8 | -9.1E-02 | 1.1E-02 |
| 9 | -1.114E+00 | 1.46E-01 |
| 10 | -1.11E-01 | 9E-03 |
| 11 | -3.1E-02 | 2E-03 |
| 12 | 0 | 0 |
| 13 | 0 | 0 |
| 14 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.31 | mm | 0.0172 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.475 | mm | 0.0358 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.598 | mm | 0.0768 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 55.807 | mm | 0.446 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.039 | mm | 0.0883 | printed | TABLE-US-00016 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 11926835.3 | mm | 95400 | printed | TABLE-US-00016 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 814.422 | mm | 6.52 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, conic
  constants, aspheric terms.
- All 14 lens faces are aspheric. The patent gives Fno 1.57, but with coefficients printed to only
  three decimals the outer rays can't be traced at that aperture, so no F-number is set.
- Aperture: the text prints this F-number.
