# Wide projection lens with intermediate picture

- lens: US12684097B2/example-10
- source: US12684097B2
- example: Example 10, tables 37A to 39 in text.md
- type: projection lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

Wide projection lens that forms an intermediate picture inside. The screen is on the side of surface
1, the display behind the last surface. By FUJIFILM Corporation, from the patent "Image forming
optical system, projection type display device, and imaging apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 33. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d31 | d33 | d39 | d43 |
|---|---|---|---|---|---|---|---|
| 1 | -7.7 | 1.82 | 67.5 | 7.16 | 7.85 | 38.19 | 0.0414 |
| 2 | -8.09 | 1.84 | 66.5 | 2.05 | 9.76 | 41.39 | 0.0414 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25.0155 | 5.9701 | 1.53097 / 55.61 | element 1, asphere |
| 2 | -53.6066 | 9.1218 | air | asphere |
| 3 | 105.6177 | 2.0007 | 1.883 / 40.8 | element 2 |
| 4 | 28.2469 | 8.6422 | air |  |
| 5 | 51.139 | 1.501 | 1.804 / 46.53 | element 3 |
| 6 | 24.0082 | 22.915 | air |  |
| 7 | -35.4648 | 3.0841 | 1.8061 / 33.27 | element 4 |
| 8 | -31.6347 | 5.1889 | air |  |
| 9 | -28.2604 | 8.1403 | 1.72916 / 54.68 | element 5 |
| 10 | -45.2413 | 8.0159 | air |  |
| 11 | -34.7572 | 4.7453 | 1.618 / 63.32 | element 6 |
| 12 | -31.3637 | 0.4991 | air |  |
| 13 | 184.125 | 5.0636 | 1.80809 / 22.76 | element 7 |
| 14 | -216.88 | 57.1212 | air |  |
| 15 | 68.6533 | 12.4922 | 1.497 / 81.61 | element 8 |
| 16 | -122.2353 | 11.2903 | air |  |
| 17 | 70.6152 | 13.8723 | 1.60311 / 60.64 | element 9 |
| 18 | -54.6799 | 1.4006 | 1.84666 / 23.78 | cemented, element 10 |
| 19 | 38.5671 | 13.803 | 1.497 / 81.61 | cemented, element 11 |
| 20 | -134.8793 | 17.593 | air |  |
| 21 | -72.962 | 8.0041 | 1.51633 / 64.06 | element 12, asphere |
| 22 | -50.3007 | 30.382 | air | asphere |
| 23 | 449.817 | 9.8601 | 1.86966 / 20.02 | element 13 |
| 24 | -128.0946 | 123.2705 | air |  |
| 25 | 274.7551 | 12.6576 | 1.7725 / 49.6 | element 14 |
| 26 | -113.5453 | 10.0097 | air |  |
| 27 | -61.0427 | 12.0155 | 1.5927 / 35.31 | element 15 |
| 28 | 362.3209 | 17.0005 | 1.755 / 52.32 | cemented, element 16 |
| 29 | -80.1649 | 73.7045 | air |  |
| 30 | -53.7827 | 3.3712 | 1.8515 / 40.78 | element 17 |
| 31 | -116.6975 | d31 | air |  |
| 32 | 161.9792 | 9.9998 | 1.55032 / 75.5 | element 18 |
| 33 | -90.2251 | d33 | air |  |
| 34 | -50.8432 | 1.0016 | 1.883 / 40.8 | element 19 |
| 35 | 91.0694 | 0.0794 | air |  |
| 36 | 94.9209 | 6.8813 | 1.52841 / 76.45 | element 20 |
| 37 | -63.5831 | 0.2714 | air |  |
| 38 | 109.5798 | 9.1918 | 1.497 / 81.61 | element 21 |
| 39 | -61.8701 | d39 | air |  |
| 40 | 64.7913 | 7 | 1.76182 / 26.52 | element 22 |
| 41 | -1837.8716 | 21 | air |  |
| 42 | infinity | 42.8 | 1.51633 / 64.14 | element 23 |
| 43 | infinity | d43 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.83948262 | -2.77121E-04 | 1.2951561E-04 | -5.2349205E-06 | -5.2693892E-08 | 9.2071627E-09 | -1.4804846E-10 | -6.3934926E-12 | 2.3349135E-13 | 8.578378E-16 | -1.4005856E-16 | 1.183149E-18 | 3.908964E-20 | -6.7583934E-22 | -3.7831167E-24 | 1.428154E-25 | -3.5018362E-28 | -1.1022835E-29 | 7.0501919E-32 |
| 2 | -0.23367748 | 1.407384E-05 | 5.3218626E-05 | 5.2044925E-07 | -1.8464135E-07 | 2.990895E-09 | 2.124754E-10 | -5.8128018E-12 | -1.4247117E-13 | 5.8089986E-15 | 3.6696356E-17 | -3.0504789E-18 | 4.7306134E-21 | 9.1173106E-22 | -5.6683505E-24 | -1.4039867E-25 | 1.2737026E-27 | 8.9976267E-30 | -9.9427321E-32 |
| 21 | 0 | -2.1260454E-04 | 5.084295E-05 | -2.1974764E-06 | -3.1871849E-07 | 4.4902416E-08 | -1.2980867E-09 | -9.2553954E-11 | 5.2507127E-12 | 1.301109E-13 | -1.1750403E-14 | -4.5321796E-17 | 1.3248149E-17 | -4.1056393E-20 | -8.4655075E-21 | 4.3241068E-23 | 2.8477779E-24 | -9.756071E-27 | -4.2342157E-28 |
| 22 | 0 | -1.351415E-04 | 4.533862E-05 | -1.9554626E-06 | -8.6957295E-08 | 1.6554504E-08 | -4.2915656E-10 | -3.9656921E-11 | 1.9963634E-12 | 4.4693615E-14 | -3.6675836E-15 | -2.0061572E-17 | 3.6349688E-18 | -2.9506406E-21 | -2.0414796E-21 | 5.3716537E-24 | 6.1481907E-25 | -1.2312071E-27 | -7.779382E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -7.7 | mm | 0.023 | printed | Example 10, tables 37A to 39 in text.md |
| f_2 | focal length | position 2 | -8.09 | mm | 0.024 | printed | Example 10, tables 37A to 39 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 0.0414 | mm | 0.07 | printed | Example 10, tables 37A to 39 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 0.0414 | mm | 0.07 | printed | Example 10, tables 37A to 39 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the third order term of surface 22 is printed 1.3514150E-04 and taken as
  -1.3514150E-04. As printed the picture is blurred by up to 1.5 mm off the axis, with the minus
  sign by 0.02 mm. Focal length and image distance do not depend on it.
- The patent numbers the last four surfaces 41 to 44 and has no surface 40. Here they are surfaces
  40 to 43.
- The focal length is negative because of the picture inside the lens. The patent prints it without
  sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
