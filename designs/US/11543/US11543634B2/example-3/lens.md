# Miniature camera lens, 7 elements, 6.24 mm, f/1.87

- lens: US11543634B2/example-3
- source: US11543634B2
- example: Example 3, in text.md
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
| 1 | infinity | -0.8777 | air | 0 in the patent, stop |
| 2 | 1.881 | 1.2487 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -11.0386 | 0.03 | air | 2 in the patent, asphere |
| 4 | -192.5649 | 0.24 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.6064 | 0.0525 | air | 4 in the patent, asphere |
| 6 | 2.092 | 0.2655 | 1.65 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 2.6358 | 0.3979 | air | 6 in the patent, asphere |
| 8 | 13.7865 | 0.24 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 4.2393 | 0.436 | air | 8 in the patent, asphere |
| 10 | 1428.6226 | 0.3611 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | -11.6243 | 0.6825 | air | 10 in the patent, asphere |
| 12 | 4.2837 | 0.24 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | 3.8016 | 0.5379 | air | 12 in the patent, asphere |
| 14 | -4.6475 | 0.4176 | 1.54 / 55.9 | 13 in the patent, element 7, asphere |
| 15 | 25.996 | 0.3921 | air | 14 in the patent, asphere |
| 16 | infinity | 0.11 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.2982 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0053 | -2.2182E-03 | -3.4003E-03 | 6.7692E-03 | -1.0752E-02 | 1.005E-02 | -5.8682E-03 | 2.0567E-03 |
| 3 | -3.888 | -2.0453E-02 | 3.411E-02 | -1.4404E-02 | -1.411E-02 | 2.7124E-02 | -1.9957E-02 | 7.9222E-03 |
| 4 | -99 | -4.2262E-02 | 5.0898E-02 | -2.8622E-02 | -1.5703E-02 | 4.8686E-02 | -4.3157E-02 | 1.9529E-02 |
| 5 | 0.0446 | -1.6583E-01 | 1.6043E-01 | -2.572E-01 | 2.9242E-01 | -1.5056E-01 | -1.3425E-02 | 5.3502E-02 |
| 6 | 0.0055 | -1.7171E-01 | 1.2855E-01 | -1.8111E-01 | 1.5156E-01 | 1.2687E-01 | -3.7405E-01 | 3.1056E-01 |
| 7 | -0.9357 | -1.4341E-02 | 5.9291E-02 | -1.768E-01 | 7.0261E-01 | -1.4553E+00 | 1.9388E+00 | -1.6482E+00 |
| 8 | -5.0656 | -3.2574E-02 | 6.3471E-02 | 1.4309E-01 | -4.6019E-01 | 8.752E-01 | -1.0278E+00 | 7.0357E-01 |
| 9 | -1.3453 | -5.8853E-02 | 1.0474E-01 | -8.2533E-02 | 2.0809E-01 | -4.3352E-01 | 5.7696E-01 | -4.6958E-01 |
| 10 | -99 | -1.0876E-01 | -1.7367E-01 | 1.0238E+00 | -3.7515E+00 | 8.3668E+00 | -1.1663E+01 | 9.889E+00 |
| 11 | 38.7387 | -1.0384E-01 | -1.93E-02 | 1.8065E-01 | -6.3873E-01 | 1.2377E+00 | -1.4406E+00 | 1.0009E+00 |
| 12 | -72.9014 | -1.4562E-01 | 5.627E-02 | -2.0255E-01 | 3.2428E-01 | -3.55E-01 | 2.5809E-01 | -1.1121E-01 |
| 13 | -97.0044 | -1.0677E-01 | -4.659E-02 | 7.1134E-02 | -8.1032E-02 | 5.5173E-02 | -1.7032E-02 | 1.4873E-03 |
| 14 | 2.575 | -3.3324E-01 | 4.1588E-01 | -3.8706E-01 | 2.7976E-01 | -1.4146E-01 | 4.6799E-02 | -9.5591E-03 |
| 15 | 53.4826 | -3.3172E-01 | 3.565E-01 | -3.1E-01 | 2.0655E-01 | -9.6737E-02 | 2.9904E-02 | -5.778E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -3.9941E-04 | 3.2584E-05 |
| 3 | -1.6672E-03 | 1.4643E-04 |
| 4 | -4.5598E-03 | 4.36E-04 |
| 5 | -2.3278E-02 | 3.3471E-03 |
| 6 | -1.1563E-01 | 1.6477E-02 |
| 7 | 7.9829E-01 | -1.6419E-01 |
| 8 | -2.5304E-01 | 3.6969E-02 |
| 9 | 2.0494E-01 | -3.4113E-02 |
| 10 | -4.6772E+00 | 9.4438E-01 |
| 11 | -3.852E-01 | 6.3491E-02 |
| 12 | 2.5436E-02 | -2.3745E-03 |
| 13 | 2.8263E-04 | -4.8242E-05 |
| 14 | 1.0917E-03 | -5.3343E-05 |
| 15 | 6.3122E-04 | -2.9673E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.24 | mm | 0.134 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 1.7 %
  short (6.133 instead of 6.24 mm). With the usual indices of these plastics, 1.546 for 1.55 and
  1.666 for 1.67, it is 6.236 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 6.133 mm and the patent prints 6.24. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
