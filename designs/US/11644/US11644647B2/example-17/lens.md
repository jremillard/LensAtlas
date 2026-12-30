# Camera lens, 7 elements

- lens: US11644647B2/example-17
- source: US11644647B2
- example: Example 17, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system having
seven lenses of various refractive powers". It has 7 elements and one aspheric surface. The patent prints no focal length; the table gives 4.111 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.05005 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7502 | 0.6827 | 1.544 / 56.114 | element 1, asphere |
| 2 | 7.4508 | 0.1001 | air |  |
| 3 | 5.377 | 0.22 | 1.661 / 20.353 | element 2 |
| 4 | 2.7475 | 0.3546 | air |  |
| 5 | 6.4235 | 0.4429 | 1.544 / 56.114 | element 3 |
| 6 | 11.4085 | 0.2358 | air |  |
| 7 | 9.7643 | 0.2971 | 1.544 / 56.114 | element 4 |
| 8 | 21.6599 | 0.2322 | air |  |
| 9 | -3.7199 | 0.2363 | 1.544 / 56.114 | element 5 |
| 10 | -3.8701 | 0.1 | air |  |
| 11 | 5.6702 | 0.5693 | 1.544 / 56.114 | element 6 |
| 12 | -2.6494 | 0.3771 | air |  |
| 13 | -6.4349 | 0.32 | 1.544 / 56.114 | element 7 |
| 14 | 1.6732 | 0.1493 | air |  |
| 15 | infinity | 0.11 | air |  |
| 16 | infinity | 0.63 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.804 | 1.56E-02 | 2.71E-02 | -3.89E-02 | 1.48E-02 | 4.7E-02 | 2E+00 | -7.17E-02 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 3.98E-02 | -8.2E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.63 | mm | 0.082 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4.111 mm follows from the table.
