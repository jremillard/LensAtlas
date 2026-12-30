# Miniature camera lens, 6 elements, f/2.62

- lens: US11112584B2/table-4
- source: US11112584B2
- example: Table 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.6
- f_number: 2.62
- half_field_deg: 34.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Imaging lens assembly".
It has 6 elements and 9 aspheric surfaces. The patent prints no focal length; the table gives 4.546
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2403 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4766 | 1.0067 | 1.55 / 56.1 | element 1, asphere |
| 2 | 11.1899 | 0.0419 | air | asphere |
| 3 | 4.6833 | 0.19 | 1.67 / 20.4 | element 2 |
| 4 | 1.8778 | 0.2705 | air | asphere |
| 5 | 8.42 | 0.2638 | 1.54 / 55.9 | element 3, asphere |
| 6 | 21.0339 | 0.6069 | air |  |
| 7 | -13.6458 | 0.4801 | 1.64 / 23.5 | element 4, asphere |
| 8 | -4.2446 | 0.2417 | air |  |
| 9 | -57.8715 | 0.5155 | 1.55 / 56.1 | element 5, asphere |
| 10 | -4.6486 | 0.2417 | air | asphere |
| 11 | -1.459 | 0.1512 | 1.54 / 55.9 | element 6, asphere |
| 12 | -24.2195 | 0.8 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.6171 | 5.9324E-02 | 4.429E-03 | -2.4576E-06 | 3.7748E-03 | -1.5999E-03 | 3.7713E-04 | 1.1457E-05 | -4.1138E-05 | -7.5131E-05 |
| 2 | -1.2533 | 3.7388E-05 | -6.3381E-04 | -1.7545E-03 | -2.5663E-03 | -1.9686E-03 | -4.5341E-04 | 1.247E-03 | 1.4535E-12 | 5.2187E-12 |
| 4 | -1.566 | 7.8329E-02 | 9.1537E-02 | -5.9035E-01 | 2.6145E+00 | -4.9665E+00 | 3.6474E+00 | 3.8215E-12 | 1.0865E-12 | 4.5057E-13 |
| 5 | 2.1945 | 1.5225E-03 | 8.1482E-03 | 7.5895E-02 | -5.1519E-01 | 1.1889E+00 | -8.7922E-01 | 1.9484E-13 | 8.3709E-13 | 4.2787E-13 |
| 7 | 44.721 | 6.9836E-03 | -1.98E-02 | 5.1304E-03 | 8.8926E-04 | 4.046E-04 | -2.4947E-04 | 3.7806E-07 | -4.2042E-07 | -7.0945E-07 |
| 9 | 67.0729 | -5.1295E-02 | 8.5695E-04 | 4.3635E-04 | -7.3517E-06 | 2.0703E-06 | -7.1883E-06 | 7.332E-07 | 2.7163E-07 | 7.7732E-08 |
| 10 | 3.1248 | -8.2605E-03 | -7.3216E-04 | 4.1866E-06 | 1.2931E-04 | 1.0348E-05 | -5.081E-07 | -5.8704E-09 | -3.2037E-09 | -6.2631E-10 |
| 11 | -1.3397 | 3.6652E-02 | 3.3641E-03 | -8.065E-04 | -3.4091E-05 | 5.2483E-07 | 5.3276E-07 | 3.4165E-08 | 3.5466E-09 | 9.7224E-11 |
| 12 | 90.6728 | -7.9851E-03 | 2.6587E-03 | -8.4644E-04 | 1.2708E-04 | -5.5743E-06 | -4.5512E-07 | 4.3894E-09 | 3.3374E-10 | -4.1432E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.8 | mm | 0.091 | printed | last thickness of the lens table in text.md |
| f | focal length |  | 4.6 | mm | 0.0679 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 1.2 %
  short (4.546 instead of 4.6 mm). With the usual indices of these plastics, 1.546 for 1.55 and
  1.666 for 1.67, it is 4.602 mm.
- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4.546 mm follows from the table.
