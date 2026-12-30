# Miniature camera lens, 4 elements, 1.78 mm

- lens: US11971521B2/example-7
- source: US11971521B2
- example: Example 7, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.78
- f_number: not given
- half_field_deg: 41.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 1.78 mm, with a half field of 41.7
degrees.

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
- Half field: 41.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.0582 | air | 0 in the patent, stop |
| 2 | 1.4305 | 0.2169 | 1.53 / 56.2 | 1 in the patent, element 1, asphere |
| 3 | 1.1587 | 0.1109 | air | 2 in the patent, asphere |
| 4 | 1.0213 | 0.4204 | 1.63 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 1.4049 | 0.2402 | air | 4 in the patent, asphere |
| 6 | 50 | 0.5207 | 1.53 / 56.2 | 5 in the patent, element 3, asphere |
| 7 | 1.4017 | 0.0808 | air | 6 in the patent, asphere |
| 8 | 0.4533 | 0.3368 | 1.63 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 0.955 | 0.3526 | air | 8 in the patent, asphere |
| 10 | infinity | 0.22 | 1.51 / 64.2 | 9 in the patent |
| 11 | infinity | 0.4706 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -8.6391 | 5.9227E-02 | -5.1047E-01 | 1.0064E+01 | -6.9246E+01 | 2.6102E+02 | -5.8798E+02 | 7.8378E+02 |
| 3 | -25.2677 | 5.9878E-01 | -7.9692E+00 | 4.6585E+01 | -1.7677E+02 | 4.4039E+02 | -7.114E+02 | 7.1147E+02 |
| 4 | -5.1297 | -2.7231E-01 | 5.0512E-01 | -7.824E+00 | 3.5799E+01 | -1.0003E+02 | 1.8026E+02 | -2.0317E+02 |
| 5 | -30.2415 | 1.0279E+00 | -4.6251E+00 | 1.2796E+01 | -2.8771E+01 | 5.0656E+01 | -6.3759E+01 | 5.0755E+01 |
| 6 | -99 | 2.3215E-02 | 1.0923E+00 | -6.8997E+00 | 2.4556E+01 | -5.6248E+01 | 8.3827E+01 | -7.7512E+01 |
| 7 | -76.3521 | -3.0912E+00 | 1.3425E+01 | -4.4516E+01 | 1.0754E+02 | -1.801E+02 | 1.999E+02 | -1.3755E+02 |
| 8 | -4.9727 | 1.0565E+00 | -5.3786E+00 | 1.4552E+01 | -2.9684E+01 | 4.5192E+01 | -4.8154E+01 | 3.3073E+01 |
| 9 | -0.8635 | 1.0946E+00 | -6.7129E+00 | 1.6618E+01 | -2.5851E+01 | 2.6631E+01 | -1.8153E+01 | 7.876E+00 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -5.6919E+02 | 1.7164E+02 |
| 3 | -3.9834E+02 | 9.4338E+01 |
| 4 | 1.2774E+02 | -3.3072E+01 |
| 5 | -2.2284E+01 | 4.0722E+00 |
| 6 | 3.9787E+01 | -8.5677E+00 |
| 7 | 5.217E+01 | -8.1419E+00 |
| 8 | -1.2976E+01 | 2.1926E+00 |
| 9 | -1.9704E+00 | 2.1627E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.78 | mm | 0.041 | printed | lens table of Example 7 in text.md |
| f_element1 | focal length of element 1 in air |  | -16.01 | mm | 0.128 | printed | lens table of Example 7 in text.md |
| f_element2 | focal length of element 2 in air |  | 4.14 | mm | 0.0331 | printed | lens table of Example 7 in text.md |
| f_element3 | focal length of element 3 in air |  | -2.75 | mm | 0.022 | printed | lens table of Example 7 in text.md |
| f_element4 | focal length of element 4 in air |  | 1.08 | mm | 0.00864 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 1.811 mm and the patent prints 1.78. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
