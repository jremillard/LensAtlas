# Miniature camera lens, 6 elements, 5.88 mm, f/1.33

- lens: US11914109B2/example-1
- source: US11914109B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.88
- f_number: 1.33
- half_field_deg: 22.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Camera lens group
including six lenses of ++−+−−, ++−++−, ++−+−+ or −+−++− refractive powers". It has 6 elements and
12 aspheric surfaces. The focal length is 5.88 mm at f/1.33, with a half field of 22.7 degrees.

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
- Half field: 22.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.9539 | air | 0 in the patent, stop |
| 2 | 2.712 | 0.865 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 2.9515 | 0.02 | air | 2 in the patent, asphere |
| 4 | 1.7771 | 1.146 | 1.55 / 56.1 | 3 in the patent, element 2, asphere |
| 5 | 15.9443 | 0.07 | air | 4 in the patent, asphere |
| 6 | -9.423 | 0.2401 | 1.67 / 19.2 | 5 in the patent, element 3, asphere |
| 7 | 2.972 | 0.2558 | air | 6 in the patent, asphere |
| 8 | 1.6751 | 0.2986 | 1.67 / 19.2 | 7 in the patent, element 4, asphere |
| 9 | 2.0979 | 1.1213 | air | 8 in the patent, asphere |
| 10 | 157.5473 | 0.5526 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | 136.2518 | 0.3272 | air | 10 in the patent, asphere |
| 12 | 2.5871 | 0.33 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | 2.0213 | 0.1743 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.639 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.126 | 2.3461E-03 | -1.2016E-03 | -2.7936E-03 | 1.1772E-02 | -2.0212E-02 | 2.0691E-02 | -1.4046E-02 |
| 3 | 0.001 | -1.3222E-01 | 2.8834E-01 | -5.7087E-01 | 8.2522E-01 | -8.5364E-01 | 6.3619E-01 | -3.451E-01 |
| 4 | -0.9568 | -1.1929E-01 | 2.9847E-01 | -6.1609E-01 | 9.1593E-01 | -9.5952E-01 | 7.0549E-01 | -3.6028E-01 |
| 5 | -85.9696 | 6.4109E-02 | -1.0723E-01 | -2.2449E-01 | 1.5246E+00 | -3.4675E+00 | 4.5539E+00 | -3.9206E+00 |
| 6 | -4.5862 | 7.0041E-02 | 5.5864E-03 | -3.5922E-01 | 1.644E+00 | -3.7864E+00 | 5.3985E+00 | -5.2494E+00 |
| 7 | 0.4364 | -1.0711E-01 | 5.4507E-01 | -2.6219E+00 | 1.1583E+01 | -3.7181E+01 | 8.4468E+01 | -1.3741E+02 |
| 8 | 0.0099 | -1.5887E-01 | -2.498E-01 | 3.2122E+00 | -1.8857E+01 | 7.1577E+01 | -1.8713E+02 | 3.4651E+02 |
| 9 | 0.761 | -9.7812E-02 | 3.7958E-01 | -4.2704E+00 | 3.1216E+01 | -1.5089E+02 | 4.9827E+02 | -1.151E+03 |
| 10 | 99 | -4.7713E-02 | 3.6268E-03 | 1.4205E-01 | -6.6169E-01 | 1.4946E+00 | -2.08E+00 | 1.8668E+00 |
| 11 | 99 | -1.7785E-01 | 4.1756E-01 | -1.0906E+00 | 2.1635E+00 | -3.11E+00 | 3.1983E+00 | -2.3481E+00 |
| 12 | -14.3018 | -3.0872E-01 | 2.3983E-01 | -1.827E-01 | 1.301E-01 | -5.7412E-02 | -1.814E-02 | 5.2331E-02 |
| 13 | -5.4144 | -2.4406E-01 | 9.9245E-02 | 1.8871E-01 | -5.5416E-01 | 7.759E-01 | -7.125E-01 | 4.6003E-01 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 2 | 6.601E-03 | -2.1849E-03 | 5.0911E-04 | -8.1922E-05 | 8.6837E-06 | -5.4666E-07 | 1.5506E-08 |
| 3 | 1.3702E-01 | -3.972E-02 | 8.2966E-03 | -1.2135E-03 | 1.1772E-04 | -6.7891E-06 | 1.7585E-07 |
| 4 | 1.2316E-01 | -2.5057E-02 | 1.5135E-03 | 6.3274E-04 | -1.8564E-04 | 2.1093E-05 | -9.258E-07 |
| 5 | 2.3378E+00 | -9.8998E-01 | 2.9918E-01 | -6.3497E-02 | 9.0402E-03 | -7.7805E-04 | 3.0657E-05 |
| 6 | 3.6627E+00 | -1.8738E+00 | 7.0103E-01 | -1.8671E-01 | 3.344E-02 | -3.5964E-03 | 1.749E-04 |
| 7 | 1.6138E+02 | -1.3673E+02 | 8.2635E+01 | -3.4691E+01 | 9.6028E+00 | -1.575E+00 | 1.1589E-01 |
| 8 | -4.607E+02 | 4.4091E+02 | -3.0088E+02 | 1.4272E+02 | -4.4681E+01 | 8.2968E+00 | -6.917E-01 |
| 9 | 1.8867E+03 | -2.2037E+03 | 1.8197E+03 | -1.037E+03 | 3.878E+02 | -8.5593E+01 | 8.4473E+00 |
| 10 | -1.0543E+00 | 3.2097E-01 | -4.3834E-03 | -3.6869E-02 | 1.426E-02 | -2.4058E-03 | 1.6042E-04 |
| 11 | 1.2194E+00 | -4.3648E-01 | 1.0121E-01 | -1.2806E-02 | 2.2462E-04 | 1.4919E-04 | -1.3544E-05 |
| 12 | -4.2502E-02 | 2.0164E-02 | -6.1779E-03 | 1.239E-03 | -1.5773E-04 | 1.1625E-05 | -3.8064E-07 |
| 13 | -2.1396E-01 | 7.2068E-02 | -1.7422E-02 | 2.9459E-03 | -3.307E-04 | 2.2137E-05 | -6.6872E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.88 | mm | 0.2 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 5.723 mm and the patent prints 5.88. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
- The aspheric terms go to the 30th order and are printed with five digits. Real rays focus within
  0.004 mm in the inner 60 % of the pupil; at its edge the rounding of the terms leaves a larger
  blur.
