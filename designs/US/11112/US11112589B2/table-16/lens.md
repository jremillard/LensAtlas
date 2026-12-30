# Miniature camera lens, 4 elements, 2.8 mm, f/1.99

- lens: US11112589B2/table-16
- source: US11112589B2
- example: Table 16, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.8
- f_number: 1.99
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 2.8 mm at f/1.99.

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
- Field: image heights up to 2.4.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1429 | air | 0 in the patent, stop |
| 2 | 1.6482 | 0.4037 | 1.53 / 55.8 | 1 in the patent, element 1, asphere |
| 3 | 7.1473 | 0.5321 | air | 2 in the patent, asphere |
| 4 | -7.9741 | 0.2673 | 1.53 / 55.8 | 3 in the patent, element 2, asphere |
| 5 | -11.9461 | 0.3959 | air | 4 in the patent, asphere |
| 6 | -0.8009 | 0.4202 | 1.62 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | -0.8451 | 0.035 | air | 6 in the patent, asphere |
| 8 | 1.4025 | 0.8 | 1.62 / 23.5 | 7 in the patent, element 4, asphere |
| 9 | 1.2332 | 0.4459 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.664 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.8248 | -2.4371E-03 | -3.1302E-02 | 4.658E-01 | -3.6093E+00 | 1.0166E+01 | -1.3522E+01 | 6.6493E+00 |
| 3 | 48.5991 | 9.6619E-03 | -1.7812E+00 | 1.4552E+01 | -6.8614E+01 | 1.7681E+02 | -2.3653E+02 | 1.281E+02 |
| 4 | 96.3856 | -2.2091E-01 | -1.5921E-01 | -2.199E+00 | 1.29E+01 | -3.4628E+01 | 4.4338E+01 | -2.0629E+01 |
| 5 | 59.6649 | -6.6381E-02 | -4.0008E-01 | -2.3453E-01 | 3.2551E+00 | -8.075E+00 | 9.0148E+00 | -3.6455E+00 |
| 6 | -0.6995 | 7.0116E-01 | -1.7113E+00 | 2.7923E+00 | -3.3593E+00 | 3.3215E+00 | -1.8483E+00 | 3.5374E-01 |
| 7 | -2.4869 | -1.3311E-01 | -2.1826E-01 | 7.0138E-01 | -1.4699E+00 | 1.9116E+00 | -1.164E+00 | 2.5946E-01 |
| 8 | -0.6897 | -2.5052E-01 | 1.5252E-01 | -6.7842E-02 | 2.0155E-02 | -4.0278E-03 | 4.9041E-04 | -2.7403E-05 |
| 9 | -7.0825 | -2.2718E-02 | -1.1304E-02 | 1.4416E-02 | -5.6724E-03 | 1.007E-03 | -7.8007E-05 | 1.62E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.8 | mm | 0.0212 | printed | Table 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 0.6 %
  short (2.783 instead of 2.8 mm).
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 2.783 mm and the patent prints 2.8. The indices are printed with two
  decimals only, which explains the difference; real rays focus sharply at the printed image plane.
  The tolerance of the expected value is wide enough for this.
