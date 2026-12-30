# Miniature camera lens, 5 elements

- lens: US8351132B2/example-5
- source: US8351132B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 5 elements and 9 aspheric surfaces. The patent prints no focal length; the table gives 4.247 mm.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.24 | air |  |
| 2 | 1.788 | 1.03 | 1.53367 / 55.87 | element 1, asphere |
| 3 | -8.947 | 0.05 | air | asphere |
| 4 | 37.841 | 0.35 | 1.6142 / 25.6 | element 2, asphere |
| 5 | 2.962 | 0.62 | air | asphere |
| 6 | -3.561 | 0.29 | 1.617 / 27.2 | element 3, asphere |
| 7 | -4.294 | 0.6 | 1.524 / 50.4 | element 4, asphere |
| 8 | -0.974 | 0.1 | air | asphere |
| 9 | -21.383 | 0.52 | 1.53367 / 55.87 | element 5, asphere |
| 10 | 1.192 | 0.6 | air | asphere |
| 11 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 12 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.717 | 5.41868E-03 | 7.11784E-04 | 6.31601E-03 | -1.57879E-02 | 0 | 0 |
| 3 | 1.447 | -5.82913E-02 | -3.1797E-02 | 4.34054E-03 | 2.3357E-03 | 0 | 0 |
| 4 | -0.013 | -6.59541E-02 | -2.74697E-02 | -3.29402E-03 | 2.53063E-02 | 0 | 0 |
| 5 | 0.568 | 1.04789E-02 | -1.2699E-02 | -4.40329E-03 | 2.10703E-02 | -5.00015E-03 | 0 |
| 6 | 9.279 | 2.04861E-02 | 1.50804E-02 | -1.57867E-02 | 9.10052E-03 | -1.66094E-03 | 0 |
| 7 | 0.418 | -2.22894E-02 | -1.0951E-02 | 0 | 0 | 0 | 0 |
| 8 | -3.758 | -2.8459E-02 | -2.51788E-03 | 1.42327E-02 | -3.83965E-03 | 2.13172E-05 | 0 |
| 9 | 0 | -5.12228E-02 | 1.95939E-03 | 3.64575E-03 | -5.41573E-04 | 4.33386E-06 | 0 |
| 10 | -9.213 | -6.09156E-02 | 1.43598E-02 | -3.33029E-03 | 3.02825E-04 | -3.58157E-06 | -1E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.59 | mm | 0.085 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4.247 mm follows from the table.
