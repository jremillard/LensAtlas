# Camera lens, 12 elements, 99.8 mm

- lens: US7446944B2/lens-table-4
- source: US7446944B2
- example: Lens table 4, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 99.8
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Carl Zeiss AG from the patent "Objective lens". It has 12 elements and one aspheric
surface. The focal length is 99.8 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | -1883.6 | 4.7 | 1.54075 / 47.23 | element 1 |
| 3 | 101.45 | 3.14 | air |  |
| 4 | 127.72 | 15.68 | 1.61803 / 63.33 | element 2 |
| 5 | -281.84 | 0.2 | air |  |
| 6 | 66.355 | 14.78 | 1.43876 / 94.99 | element 3 |
| 7 | 202.42 | 0.1 | air |  |
| 8 | 113.83 | 4.85 | 1.80527 / 25.42 | element 4 |
| 9 | 89.125 | 14.959 | air |  |
| 10 | 52.33 | 14.19 | 1.75704 / 47.82 | element 5 |
| 11 | 381.29 | 7.54 | air |  |
| 12 | -230.02127 | 2.8 | 1.61344 / 44.29 | element 6, asphere |
| 13 | 29.64 | 16.343 | air |  |
| 14 | infinity | 18.938 | air | stop |
| 15 | -27.582 | 2.97 | 1.61344 / 44.29 | element 7 |
| 16 | 285.92 | 12.52 | 1.69104 / 54.82 | element 8 |
| 17 | -41.867 | 0.55 | air |  |
| 18 | 188.36 | 8.18 | 1.69104 / 54.82 | element 9 |
| 19 | -76.076 | 0.1 | air |  |
| 20 | 110.6 | 10.69 | 1.60303 / 65.44 | element 10 |
| 21 | -46.305 | 2.8 | 1.65416 / 39.63 | element 11 |
| 22 | 153.99 | 1 | air |  |
| 23 | 73.918 | 4.22 | 1.49702 / 81.54 | element 12 |
| 24 | 158.49 | 40.123 | air |  |
| 25 | infinity | -0.000867 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 12 | 0 | 8.669E-07 | 9.23E-11 | 2.783E-14 | -9.209E-16 | 1.576E-18 | -8.587E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 99.8 | mm | 0.399 | printed | lens table of Lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
