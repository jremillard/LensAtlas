# Miniature camera lens, 3 elements, 4.27 mm

- lens: US10996434B2/embodiment-7
- source: US10996434B2
- example: Embodiment 7, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.27
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Iris lens assembly". It
has 3 elements and 6 aspheric surfaces. The focal length is 4.27 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 260 from surface 1.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.0763 | 0.7086 | 1.528 / 55.78 | element 1, asphere |
| 2 | 3.527 | 0.2267 | air | asphere |
| 3 | infinity | 0.6224 | air | stop in the patent, stop |
| 4 | -3.6803 | 0.24 | 1.622 / 23.53 | 3 in the patent, element 2, asphere |
| 5 | 6.7417 | 0.636 | air | 4 in the patent, asphere |
| 6 | -3.7348 | 0.3489 | 1.528 / 55.78 | 5 in the patent, element 3, asphere |
| 7 | -12.3958 | 0.3373 | air | 6 in the patent, asphere |
| 8 | infinity | 0.21 | 1.517 / 64.17 | 7 in the patent |
| 9 | infinity | 0.4057 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.1912 | 1.0754E-02 | -5.3431E-02 | 2.6513E-01 | -6.4481E-01 | 9.0158E-01 | -6.531E-01 | 1.9753E-01 |
| 2 | 8.0385 | 3.6844E-03 | -2.8255E-05 | -5.6475E-02 | 1.7004E-01 | -2.3734E-01 | 1.1978E-01 | -8.3061E-03 |
| 4 | -65.162 | -2.2816E-01 | -2.324E+00 | 3.6583E+01 | -3.5951E+02 | 2.1563E+03 | -8.1042E+03 | 1.8472E+04 |
| 5 | -8.91 | 1.0828E-01 | 8.2726E-01 | -1.1992E+01 | 9.8413E+01 | -4.9526E+02 | 1.5589E+03 | -2.999E+03 |
| 6 | -99 | -3.6045E-01 | 9.4189E-01 | -2.3712E+00 | 4.6287E+00 | -6.05E+00 | 5.0582E+00 | -2.5606E+00 |
| 7 | -99 | -2.4676E-01 | 5.6355E-01 | -2.0539E+00 | 4.9716E+00 | -7.9696E+00 | 8.2582E+00 | -5.3014E+00 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 4 | -2.3307E+04 | 1.2441E+04 |
| 5 | 3.2285E+03 | -1.4914E+03 |
| 6 | 7.0858E-01 | -8.1904E-02 |
| 7 | 1.9039E+00 | -2.9015E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.27 | mm | 0.0171 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
