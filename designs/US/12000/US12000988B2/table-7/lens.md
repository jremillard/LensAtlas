# Miniature camera lens, 10 elements, 7.47 mm, f/1.8

- lens: US12000988B2/table-7
- source: US12000988B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.47
- f_number: 1.8
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Camera lens group". It
has 10 elements and 20 aspheric surfaces. The focal length is 7.47 mm at f/1.8, with a half field of
38.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5997 behind surface 1, as printed in the patent.
- F-number 1.8 (focal length divided by entrance pupil diameter).
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.2698 | 1 | 1.55 / 56.1 | element 1, asphere |
| 2 | 9.0325 | 0.1165 | air | asphere |
| 3 | 14.9327 | 0.28 | 1.67 / 20.4 | element 2, asphere |
| 4 | 17.7740 | 0.0362 | air | asphere |
| 5 | 31.3091 | 0.36 | 1.67 / 20.4 | element 3, asphere |
| 6 | 7.6442 | 0.0693 | air | asphere |
| 7 | 3.9909 | 0.7135 | 1.55 / 56.1 | element 4, asphere |
| 8 | 11.5271 | 0.2964 | air | asphere |
| 9 | 7.0510 | 0.36 | 1.67 / 20.4 | element 5, asphere |
| 10 | 6.1782 | 0.5698 | air | asphere |
| 11 | -6.8067 | 0.36 | 1.55 / 56.1 | element 6, asphere |
| 12 | -4.9457 | 0.04 | air | asphere |
| 13 | 200.0000 | 0.6692 | 1.68 / 19.2 | element 7, asphere |
| 14 | -25.5066 | 0.5532 | air | asphere |
| 15 | -20.9016 | 0.4852 | 1.67 / 20.4 | element 8, asphere |
| 16 | -17.4431 | 0.5266 | air | asphere |
| 17 | -5.0726 | 0.56 | 1.62 / 23.5 | element 9, asphere |
| 18 | -7.8770 | 0.3175 | air | asphere |
| 19 | -4.7857 | 0.55 | 1.55 / 56.1 | element 10, asphere |
| 20 | 19.3788 | 0.2404 | air | asphere |
| 21 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 22 | infinity | 0.3863 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.4822 | -9.5371E-04 | -8.9049E-04 | 1.6332E-04 | -4.3862E-05 | -6.8055E-05 | 4.7216E-05 | -1.3402E-05 | 1.8762E-06 | -1.0474E-07 |
| 2 | -99 | 8.4457E-03 | -2.395E-02 | 2.9644E-02 | -2.4375E-02 | 1.3025E-02 | -4.3913E-03 | 8.9434E-04 | -9.9806E-05 | 4.6653E-06 |
| 3 | -99 | -8.6664E-03 | -2.1698E-02 | 5.1175E-02 | -5.1308E-02 | 3.041E-02 | -1.1176E-02 | 2.4796E-03 | -3.0264E-04 | 1.556E-05 |
| 4 | 70.1646 | 1.2421E-02 | -7.4393E-02 | 1.3824E-01 | -1.3829E-01 | 8.3768E-02 | -3.1647E-02 | 7.296E-03 | -9.375E-04 | 5.1284E-05 |
| 5 | 99 | 3.6607E-02 | -8.5396E-02 | 1.221E-01 | -1.1188E-01 | 6.5274E-02 | -2.397E-02 | 5.3941E-03 | -6.8022E-04 | 3.6692E-05 |
| 6 | -48.0147 | 3.2626E-02 | -5.8269E-02 | 5.5489E-02 | -3.6781E-02 | 1.7438E-02 | -5.4978E-03 | 1.0926E-03 | -1.2645E-04 | 6.5688E-06 |
| 7 | 0.899 | 3.2661E-03 | -3.3748E-02 | 3.447E-02 | -2.1324E-02 | 8.4837E-03 | -1.9264E-03 | 1.9365E-04 | 4.0904E-06 | -1.789E-06 |
| 8 | 34.046 | -1.7105E-02 | 1.2927E-04 | -3.065E-03 | 2.7685E-03 | -1.692E-03 | 8.0817E-04 | -2.4196E-04 | 4.2491E-05 | -3.5991E-06 |
| 9 | -17.554 | -2.7824E-02 | -4.8937E-04 | -5.7943E-03 | 9.0956E-03 | -6.1965E-03 | 2.8337E-03 | -8.3222E-04 | 1.3658E-04 | -9.6736E-06 |
| 10 | -42.3175 | 3.4016E-03 | -1.2049E-02 | 6.0292E-03 | -2.0809E-03 | 1.8869E-03 | -1.1707E-03 | 4.0169E-04 | -7.3103E-05 | 5.4576E-06 |
| 11 | -2.0699 | 7.0209E-03 | 9.978E-03 | -3.7944E-03 | -4.8966E-03 | 5.3192E-03 | -2.3166E-03 | 5.1579E-04 | -5.616E-05 | 2.2198E-06 |
| 12 | 0.3828 | -8.5856E-03 | 4.3109E-02 | -3.1313E-02 | 9.5913E-03 | 3.7395E-04 | -1.1644E-03 | 3.4597E-04 | -4.4376E-05 | 2.1783E-06 |
| 13 | -99 | -1.8417E-02 | 1.7416E-02 | -1.5113E-02 | 6.1263E-03 | -1.19E-03 | 7.1452E-05 | 1.3949E-05 | -2.8228E-06 | 1.4986E-07 |
| 14 | 46.2742 | 5.5093E-04 | -2.0257E-02 | 1.6152E-02 | -9.0849E-03 | 3.3103E-03 | -7.6497E-04 | 1.0871E-04 | -8.5868E-06 | 2.8563E-07 |
| 15 | -60.4736 | 7.2955E-03 | -3.4351E-02 | 1.8976E-02 | -6.5669E-03 | 1.4046E-03 | -1.7559E-04 | 1.1728E-05 | -3.1776E-07 | -4.7204E-10 |
| 16 | 26.849 | 1.8464E-02 | -3.151E-02 | 1.5783E-02 | -4.5248E-03 | 8.1924E-04 | -9.6354E-05 | 7.257E-06 | -3.2144E-07 | 6.3824E-09 |
| 17 | 0.279 | 2.2191E-02 | -1.9641E-02 | 6.6747E-03 | -9.276E-04 | -4.0575E-05 | 2.8986E-05 | -3.6212E-06 | 1.9727E-07 | -4.122E-09 |
| 18 | 1.1256 | 2.6199E-02 | -1.445E-02 | 4.0272E-03 | -7.0494E-04 | 7.4814E-05 | -4.3473E-06 | 9.913E-08 | 1.4759E-09 | -7.9884E-11 |
| 19 | -2.1134 | 1.9908E-02 | -9.1036E-03 | 2.0569E-03 | -2.6063E-04 | 2.0511E-05 | -1.0307E-06 | 3.2228E-08 | -5.709E-10 | 4.3679E-12 |
| 20 | 11.555 | -2.8451E-03 | -1.4883E-03 | 3.9362E-04 | -4.5678E-05 | 2.9523E-06 | -1.0968E-07 | 2.207E-09 | -1.9286E-11 | 1.6827E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.47 | mm | 0.162 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.545 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4, 1.678 for 1.68 / 19.2 the focal length is 7.464 mm and the rays meet; with
  the printed ones it is 7.321 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Rays in the inner 85 percent of the aperture meet within 3.3 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
