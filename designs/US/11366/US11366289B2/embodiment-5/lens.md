# Miniature camera lens, 7 elements, 5.19 mm, f/1.43

- lens: US11366289B2/embodiment-5
- source: US11366289B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.25
- f_number: 1.43
- half_field_deg: 39.53
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 5.25 mm at f/1.43, with a
half field of 39.53 degrees.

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
- Half field: 39.53 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1618 | air | 0 in the patent, stop |
| 2 | 3.183 | 0.28 | 1.57 / 37.32 | 1 in the patent, element 1, asphere |
| 3 | 3.0972 | 0.2457 | air | 2 in the patent, asphere |
| 4 | 3.068 | 0.8981 | 1.55 / 56.11 | 3 in the patent, element 2, asphere |
| 5 | -14.8718 | 0.05 | air | 4 in the patent, asphere |
| 6 | 2.9097 | 0.2836 | 1.68 / 19.25 | 5 in the patent, element 3, asphere |
| 7 | 1.9308 | 0.7926 | air | 6 in the patent, asphere |
| 8 | -18.2147 | 0.9064 | 1.55 / 56.11 | 7 in the patent, element 4, asphere |
| 9 | -3.4836 | 0.2827 | air | 8 in the patent, asphere |
| 10 | -2.1267 | 0.5559 | 1.68 / 19.25 | 9 in the patent, element 5, asphere |
| 11 | -2.5793 | 0.05 | air | 10 in the patent, asphere |
| 12 | 2.6762 | 0.5175 | 1.55 / 56.11 | 11 in the patent, element 6, asphere |
| 13 | 2.4813 | 0.4896 | air | 12 in the patent, asphere |
| 14 | 1.5596 | 0.4483 | 1.54 / 55.74 | 13 in the patent, element 7, asphere |
| 15 | 1.2461 | 0.4696 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.52 / 64.17 | 15 in the patent |
| 17 | infinity | 0.84 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.2708 | -2.1047E-02 | -8.5946E-03 | 3.2187E-03 | 1.9318E-03 | -4.2306E-03 | 2.841E-03 | -9.4364E-04 |
| 3 | -0.7267 | -3.7255E-02 | -1.3535E-02 | 5.6338E-03 | 2.0933E-03 | -4.0727E-03 | 2.6791E-03 | -9.1666E-04 |
| 4 | 0.3399 | -9.2023E-03 | -8.519E-03 | 1.0485E-03 | 2.0331E-03 | -1.9968E-03 | 1.194E-03 | -4.2247E-04 |
| 5 | 37.7101 | 7.3925E-03 | -1.8435E-03 | -1.0433E-02 | 1.0004E-02 | -5.1149E-03 | 1.7314E-03 | -3.948E-04 |
| 6 | 0.0663 | -5.9344E-02 | 3.0264E-02 | -3.0804E-02 | 2.3219E-02 | -1.1751E-02 | 4.0339E-03 | -9.1364E-04 |
| 7 | -0.008 | -7.4411E-02 | 3.0312E-02 | -1.3311E-02 | -4.1671E-03 | 1.0986E-02 | -7.7937E-03 | 2.8525E-03 |
| 8 | 65.688 | -1.6568E-02 | -1.55E-04 | -3.6811E-03 | 4.9224E-03 | -4.158E-03 | 2.0311E-03 | -5.5586E-04 |
| 9 | -0.6477 | -3.5238E-02 | -3.8021E-03 | 2.5744E-02 | -2.9382E-02 | 1.9074E-02 | -7.7172E-03 | 1.9172E-03 |
| 10 | -0.8251 | -1.2961E-02 | 3.2436E-02 | -1.7281E-02 | 5.3262E-03 | -5.1858E-04 | -1.3427E-04 | 4.2826E-05 |
| 11 | -0.655 | -1.3818E-02 | 2.9937E-02 | -2.3579E-02 | 1.2554E-02 | -4.5209E-03 | 1.0928E-03 | -1.6513E-04 |
| 12 | -1.2438 | -7.2095E-03 | -4.0208E-03 | -4.3407E-04 | -2.6669E-04 | 1.7505E-04 | -2.8743E-05 | 1.6524E-06 |
| 13 | -1.631 | -1.2876E-02 | 1.4338E-02 | -1.1018E-02 | 3.7736E-03 | -7.3288E-04 | 8.6868E-05 | -6.2531E-06 |
| 14 | -1.0603 | -1.7116E-01 | 5.0346E-02 | -9.6362E-03 | 1.4927E-03 | -2.0155E-04 | 2.1177E-05 | -1.4861E-06 |
| 15 | -1.05 | -1.8328E-01 | 6.4062E-02 | -1.7011E-02 | 3.2035E-03 | -4.105E-04 | 3.4601E-05 | -1.8225E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.5932E-04 | -1.0964E-05 |
| 3 | 1.6135E-04 | -1.1538E-05 |
| 4 | 7.6999E-05 | -5.6047E-06 |
| 5 | 5.4527E-05 | -3.3958E-06 |
| 6 | 1.2423E-04 | -7.6281E-06 |
| 7 | -5.4515E-04 | 4.292E-05 |
| 8 | 7.2803E-05 | -2.7858E-06 |
| 9 | -2.6847E-04 | 1.6233E-05 |
| 10 | -4.4043E-06 | 1.5987E-07 |
| 11 | 1.3845E-05 | -4.8812E-07 |
| 12 | 1.0616E-08 | -2.9895E-09 |
| 13 | 2.5108E-07 | -4.3013E-09 |
| 14 | 5.9529E-08 | -1.0138E-09 |
| 15 | 5.4063E-08 | -6.8622E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.25 | mm | 0.0761 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 1.2 %
  short (5.189 instead of 5.25 mm). With the usual indices of these plastics, 1.546 for 1.55 and
  1.666 for 1.67, it is 5.249 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
