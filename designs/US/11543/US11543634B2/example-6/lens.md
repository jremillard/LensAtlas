# Miniature camera lens, 7 elements, 6.24 mm, f/1.87

- lens: US11543634B2/example-6
- source: US11543634B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.24
- f_number: 1.87
- half_field_deg: 23.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
group". It has 7 elements and 14 aspheric surfaces. The focal length is 6.24 mm at f/1.87, with a
half field of 23.8 degrees.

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
- Half field: 23.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.9097 | air | 0 in the patent, stop |
| 2 | 1.8627 | 1.2021 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 2110.5768 | 0.03 | air | 2 in the patent, asphere |
| 4 | 11.0372 | 0.24 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.2277 | 0.03 | air | 4 in the patent, asphere |
| 6 | 1.9386 | 0.2574 | 1.65 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 2.2533 | 0.3961 | air | 6 in the patent, asphere |
| 8 | 3.8543 | 0.2476 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 3.1815 | 0.5209 | air | 8 in the patent, asphere |
| 10 | -62.4099 | 0.3551 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | -11.346 | 0.6859 | air | 10 in the patent, asphere |
| 12 | 3.9176 | 0.24 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | 3.382 | 0.5096 | air | 12 in the patent, asphere |
| 14 | -4.443 | 0.425 | 1.54 / 55.9 | 13 in the patent, element 7, asphere |
| 15 | 26.5099 | 0.3921 | air | 14 in the patent, asphere |
| 16 | infinity | 0.11 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.2982 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0069 | -1.3931E-03 | -4.0012E-03 | 8.0607E-03 | -1.0843E-02 | 8.3695E-03 | -3.8175E-03 | 9.5083E-04 |
| 3 | -99 | -5.6757E-02 | 1.1196E-01 | -1.2351E-01 | 9.5205E-02 | -5.366E-02 | 2.1943E-02 | -6.0954E-03 |
| 4 | 38.0697 | -5.8756E-02 | 8.3388E-02 | -7.0562E-02 | 3.3218E-02 | -1.817E-03 | -6.3644E-03 | 3.5949E-03 |
| 5 | 0.6127 | -1.7431E-01 | 3.1714E-01 | -7.112E-01 | 9.1013E-01 | -6.2576E-01 | 2.2572E-01 | -3.6348E-02 |
| 6 | -0.0504 | -2.2E-01 | 3.8931E-01 | -7.3917E-01 | 6.859E-01 | -4.4629E-02 | -4.4716E-01 | 3.7652E-01 |
| 7 | -1.4696 | -4.6161E-02 | 1.5262E-01 | -1.9765E-01 | 2.4174E-01 | -2.3325E-01 | 3.0152E-01 | -3.6075E-01 |
| 8 | -19.4528 | -3.3167E-02 | 6.3319E-02 | 1.3027E-01 | -4.1948E-01 | 7.2581E-01 | -7.5445E-01 | 4.6151E-01 |
| 9 | -6.816 | -6.3922E-02 | 9.0441E-02 | 3.0226E-02 | -3.1853E-01 | 8.8907E-01 | -1.4013E+00 | 1.2972E+00 |
| 10 | -99 | -9.035E-02 | -2.1443E-01 | 1.2242E+00 | -4.234E+00 | 8.9279E+00 | -1.1807E+01 | 9.5257E+00 |
| 11 | 50.8231 | -9.8869E-02 | -2.9194E-02 | 2.5138E-01 | -8.3147E-01 | 1.5257E+00 | -1.6951E+00 | 1.1293E+00 |
| 12 | -44.4199 | -1.8146E-01 | 1.6137E-01 | -4.1784E-01 | 6.1917E-01 | -6.3078E-01 | 4.3299E-01 | -1.8166E-01 |
| 13 | -85.9128 | -8.6672E-02 | -7.8118E-02 | 1.2015E-01 | -1.4049E-01 | 1.0545E-01 | -4.2891E-02 | 9.0468E-03 |
| 14 | 2.5691 | -3.6046E-01 | 5.0898E-01 | -5.2616E-01 | 4.0611E-01 | -2.1481E-01 | 7.378E-02 | -1.5594E-02 |
| 15 | 59.5273 | -3.5221E-01 | 4.111E-01 | -3.7582E-01 | 2.5457E-01 | -1.1917E-01 | 3.6643E-02 | -7.0372E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.079E-04 | 1.8005E-06 |
| 3 | 1.002E-03 | -7.1774E-05 |
| 4 | -9.5349E-04 | 1.1176E-04 |
| 5 | 1.6351E-03 | -2.5632E-04 |
| 6 | -1.2831E-01 | 1.6262E-02 |
| 7 | 2.307E-01 | -5.6132E-02 |
| 8 | -1.5218E-01 | 2.1617E-02 |
| 9 | -6.6039E-01 | 1.4422E-01 |
| 10 | -4.2949E+00 | 8.2825E-01 |
| 11 | -4.171E-01 | 6.5886E-02 |
| 12 | 4.1364E-02 | -3.8971E-03 |
| 13 | -8.587E-04 | 1.985E-05 |
| 14 | 1.839E-03 | -9.2661E-05 |
| 15 | 7.6464E-04 | -3.5805E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.24 | mm | 0.132 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 1.7 %
  short (6.134 instead of 6.24 mm). With the usual indices of these plastics, 1.546 for 1.55 and
  1.666 for 1.67, it is 6.237 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 6.134 mm and the patent prints 6.24. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
