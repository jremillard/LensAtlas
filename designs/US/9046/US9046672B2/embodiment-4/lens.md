# Miniature camera lens, 6 elements

- lens: US9046672B2/embodiment-4
- source: US9046672B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 6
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

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens". It
has 6 elements and 12 aspheric surfaces. The patent prints no focal length; the table gives 4.159 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.647 | 0.356 | 1.544 / 56.1 | element 1, asphere |
| 3 | 3.02 | 0.104 | air | asphere |
| 4 | 2.721 | 0.477 | 1.544 / 56.1 | element 2, asphere |
| 5 | -5.437 | 0.089 | air | asphere |
| 6 | -5.549 | 0.205 | 1.64 / 23.3 | element 3, asphere |
| 7 | 3.552 | 0.225 | air | asphere |
| 8 | 15.136 | 0.428 | 1.64 / 23.3 | element 4, asphere |
| 9 | -5.886 | 0.491 | air | asphere |
| 10 | -2.328 | 0.442 | 1.64 / 23.3 | element 5, asphere |
| 11 | -2.275 | 0.149 | air | asphere |
| 12 | 8.035 | 0.712 | 1.534 / 55.7 | element 6, asphere |
| 13 | 1.572 | 0.174 | air | asphere |
| 14 | infinity | 0.27 | 1.517 / 64.2 |  |
| 15 | infinity | 0.58 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.546 | -2.54E-02 | 1.33E-02 | -7.1E-02 | 8.54E-02 | -3.8E-02 |
| 3 | 0 | -8.3E-02 | 9.92E-02 | -1.13E-01 | 1.98E-01 | -1.01E-01 |
| 4 | 0 | -5.45E-02 | 8.93E-02 | -4.35E-02 | 9.85E-02 | -7.15E-02 |
| 5 | -14.8 | 2.6E-02 | -1.2E-01 | 2.44E-02 | 7.79E-02 | -4.72E-02 |
| 6 | -37.7 | 6.86E-02 | -1.5E-01 | 1.29E-01 | 1.6E-03 | 1.9E-03 |
| 7 | 12.6 | -1.72E-02 | -5.99E-02 | 1.43E-01 | -1.03E-01 | 3.23E-02 |
| 8 | 0 | -1.06E-01 | 3.66E-02 | -8.8E-02 | 2.84E-01 | -2.02E-01 |
| 9 | 0 | -4.49E-02 | 1.14E-02 | -6.06E-02 | 1.88E-01 | -9.38E-02 |
| 10 | 0 | 1.84E-01 | -3.3E-01 | 2.14E-01 | -6.47E-02 | 5.44E-03 |
| 11 | -4.44 | 2.06E-01 | -2.88E-01 | 1.67E-01 | -4.92E-02 | 5.83E-03 |
| 12 | -263 | -7.38E-02 | -3.81E-02 | 2.99E-02 | -6.06E-03 | 4.04E-04 |
| 13 | -9.73 | -5.82E-02 | 1.2E-02 | -2.22E-03 | 2.1E-04 | -6.28E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.58 | mm | 0.083 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4.159 mm follows from the table.
