# Camera lens, 7 elements

- lens: US12210215B2/table-23
- source: US12210215B2
- example: Table 23, in text.md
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

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system
including seven lenses of various refractive powers". It has 7 elements and 4 aspheric surfaces. The patent prints no focal length; the table gives 4.41 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.05 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7773 | 0.6238 | 1.544 / 56.114 | element 1, asphere |
| 2 | 6.4566 | 0.1 | air | , asphere |
| 3 | 4.4103 | 0.2363 | 1.661 / 20.353 | element 2, asphere |
| 4 | 2.6584 | 0.4138 | air | asphere |
| 5 | 6.5879 | 0.464 | 1.544 / 56.114 | element 3 |
| 6 | 10.5233 | 0.1777 | air |  |
| 7 | 13.4749 | 0.3627 | 1.544 / 56.114 | element 4 |
| 8 | -20.23 | 0.2325 | air |  |
| 9 | -3.1831 | 0.2 | 1.661 / 20.353 | element 5 |
| 10 | -4.2151 | 0.1 | air |  |
| 11 | 6.7646 | 0.6089 | 1.544 / 56.114 | element 6 |
| 12 | -2.8792 | 0.4211 | air |  |
| 13 | -6.9958 | 0.32 | 1.544 / 56.114 | element 7 |
| 14 | 1.6934 | 0.1485 | air |  |
| 15 | infinity | 0.11 | air |  |
| 16 | infinity | 0.7007 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.5383 | 1.08E-02 | 2.09E-02 | -4.77E-02 | 7.29E-02 | -6E-02 | 2.43E-02 | -2.7E-03 |
| 2 | 5.8135 | -4.59E-02 | 1.89E-02 | 2.48E-02 | -5.59E-02 | 4.86E-02 | -2.6E-02 | 9.4E-03 |
| 3 | -10.011 | -8.5E-02 | 6.6E-02 | 2E-02 | -8.08E-02 | 7.56E-02 | -3.32E-02 | 6.9E-03 |
| 4 | -0.1875 | -5.44E-02 | 6.8E-03 | 2.6E-01 | -6.655E-01 | 9.329E-01 | -7.519E-01 | 3.313E-01 |
| 5 | 0 | -5.69E-02 | 6.3E-03 | -2.75E-02 | -4.6E-03 | 4.01E-02 | -4.85E-02 | 2.64E-02 |
| 6 | 0 | -7.75E-02 | -9.76E-02 | 2.71E-01 | -5.329E-01 | 5.567E-01 | -3.323E-01 | 1.128E-01 |
| 7 | 47.015 | -8.63E-02 | -1.024E-01 | 2.298E-01 | -2.721E-01 | 1.091E-01 | 3.92E-02 | -3.78E-02 |
| 8 | -99 | -6.03E-02 | -3.48E-02 | 5.7E-02 | -4.68E-02 | 2.41E-02 | -7E-03 | 1E-03 |
| 9 | -99 | -2.672E-01 | 6.153E-01 | -9.745E-01 | 9.138E-01 | -5.236E-01 | 1.786E-01 | -3.32E-02 |
| 10 | -0.0701 | 2.68E-02 | -3.77E-02 | -2.53E-02 | 3.5E-02 | -1.33E-02 | 2.4E-03 | -2E-04 |
| 11 | -97.721 | 1.556E-01 | -2.109E-01 | 1.424E-01 | -6.78E-02 | 2E-02 | -3.3E-03 | 3E-04 |
| 12 | -1.5998 | 2.298E-01 | -1.811E-01 | 9.05E-02 | -3.42E-02 | 8.8E-03 | -1.4E-03 | 1E-04 |
| 13 | 4.8341 | -1.142E-01 | -2.4E-03 | 3.06E-02 | -1.3E-02 | 2.7E-03 | -3E-04 | 2E-05 |
| 14 | -1.0993 | -2.618E-01 | 1.449E-01 | -5.99E-02 | 1.71E-02 | -3.2E-03 | 4E-04 | -3E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -7E-04 | 0 |
| 2 | -1.9E-03 | 0 |
| 3 | -6E-04 | 0 |
| 4 | -6.1E-02 | 0 |
| 5 | -5.3E-03 | 0 |
| 6 | -1.76E-02 | 0 |
| 7 | 6.5E-03 | 0 |
| 8 | -6E-05 | 0 |
| 9 | 2.6E-03 | 0 |
| 10 | 7E-06 | 0 |
| 11 | -1E-05 | 0 |
| 12 | -4E-06 | 0 |
| 13 | -5E-07 | 0 |
| 14 | 1E-06 | -2E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.7007 | mm | 0.088 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4.41 mm follows from the table.
