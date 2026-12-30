# Miniature camera lens, 4 elements, 2.79 mm

- lens: US11768353B2/embodiment-4
- source: US11768353B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.79
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.79 mm.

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
| 1 | infinity | -0.0718 | air | 0 in the patent, stop |
| 2 | 1.6345 | 0.604 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -14.9384 | 0.2492 | air | 2 in the patent, asphere |
| 4 | 74.4504 | 0.23 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 3.9219 | 0.283 | air | 4 in the patent, asphere |
| 6 | -3.3586 | 0.821 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -0.7329 | 0.03 | air | 6 in the patent, asphere |
| 8 | 2.72 | 0.4308 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 0.6157 | 0.5459 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.3716 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -7.184E-02 | 3.2294E-01 | -6.4953E+00 | 5.82E+01 | -3.1842E+02 | 1.0644E+03 | -2.1286E+03 |
| 3 | 0 | -2.3279E-01 | -3.6678E-01 | 6.0063E+00 | -5.6716E+01 | 3.045E+02 | -9.703E+02 | 1.8224E+03 |
| 4 | 0 | -3.9331E-01 | 4.6935E-01 | -2.6373E+00 | 1.7113E+01 | -5.9003E+01 | 1.3533E+02 | -2.0485E+02 |
| 5 | 16.8661 | -2.361E-01 | 4.384E-01 | -3.4561E+00 | 2.3156E+01 | -8.8628E+01 | 2.1337E+02 | -3.151E+02 |
| 6 | 9.595 | 9.4432E-02 | -2.445E-01 | -6.9304E-02 | -3.4803E+00 | 2.8901E+01 | -9.3488E+01 | 1.5658E+02 |
| 7 | -1 | 7.6218E-01 | -2.5214E+00 | 7.0147E+00 | -1.5154E+01 | 2.3535E+01 | -2.4858E+01 | 1.6818E+01 |
| 8 | 0 | -4.3252E-01 | 2.3437E-01 | 1.0013E-02 | -8.651E-02 | 5.4692E-02 | -1.2903E-02 | -1.4746E-03 |
| 9 | -4.4314 | -2.3096E-01 | 2.0909E-01 | -1.4778E-01 | 7.559E-02 | -2.6606E-02 | 5.8399E-03 | -6.3677E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 2.3363E+03 | -1.0821E+03 |
| 3 | -1.8648E+03 | 8.0184E+02 |
| 4 | 1.8235E+02 | -7.1497E+01 |
| 5 | 2.5874E+02 | -9.0032E+01 |
| 6 | -1.342E+02 | 4.6362E+01 |
| 7 | -6.5094E+00 | 1.0852E+00 |
| 8 | 1.2591E-03 | -1.6513E-04 |
| 9 | 4.8036E-06 | 3.5313E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.79 | mm | 0.044 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 2.76 mm and the patent prints 2.79. The indices are printed with two
  decimals only, which explains the difference; real rays focus sharply at the printed image plane.
  The tolerance of the expected value is wide enough for this.
