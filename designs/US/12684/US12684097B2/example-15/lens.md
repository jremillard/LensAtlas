# Wide projection lens with intermediate picture

- lens: US12684097B2/example-15
- source: US12684097B2
- example: Example 15, tables 57A to 59 in text.md
- type: projection lens
- elements: 24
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

| position | focal length | F-number | half field (deg) | d27 | d31 | d33 | d44 |
|---|---|---|---|---|---|---|---|
| 1 | -5.1 | 2.04 | 66.3 | 6.9 | 20.6 | 6.43 | 0.7901 |
| 2 | -5.35 | 2.04 | 65.2 | 7.98 | 16.05 | 9.91 | 0.7901 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.3204 | 7 | 1.491 / 57.58 | element 1, asphere |
| 2 | -69.1286 | 3.4332 | air | asphere |
| 3 | 61.1534 | 3.5 | 1.6968 / 55.53 | element 2 |
| 4 | 25.9784 | 7.1074 | air |  |
| 5 | 49.4855 | 3.5 | 1.91082 / 35.25 | element 3 |
| 6 | 17.5285 | 9.6172 | air |  |
| 7 | -58.0533 | 0.8009 | 1.6779 / 55.34 | element 4 |
| 8 | 32.0522 | 18.0476 | air |  |
| 9 | 321.8716 | 7.6651 | 1.834 / 37.16 | element 5 |
| 10 | -47.904 | 1.5154 | air |  |
| 11 | 62.7718 | 1.9022 | 1.89286 / 20.36 | element 6 |
| 12 | 176.5886 | 25.6062 | air |  |
| 13 | -143.7043 | 0.8 | 1.71736 / 29.52 | element 7 |
| 14 | 29.863 | 11.0643 | 1.497 / 81.61 | cemented, element 8 |
| 15 | -25.137 | 0.2998 | air |  |
| 16 | 68.0169 | 9.648 | 1.6968 / 55.53 | element 9 |
| 17 | -27.7055 | 0.8516 | 1.80518 / 25.46 | cemented, element 10 |
| 18 | 33.5432 | 8.3633 | 1.497 / 81.61 | cemented, element 11 |
| 19 | -58.4768 | 16.8635 | air |  |
| 20 | -131.3795 | 4.7 | 1.491 / 57.58 | element 12, asphere |
| 21 | -65.6855 | 14.3544 | air | asphere |
| 22 | 225.1543 | 8.0451 | 1.80518 / 25.46 | element 13 |
| 23 | -63.4897 | 23.3939 | air |  |
| 24 | 28.8232 | 8.6048 | 1.80518 / 25.46 | element 14 |
| 25 | 62.8979 | 12.941 | air |  |
| 26 | -56.2359 | 2.2889 | 1.51742 / 52.43 | element 15 |
| 27 | 39.2703 | d27 | air |  |
| 28 | -88.9371 | 0.8 | 1.51633 / 64.14 | element 16 |
| 29 | 44.2548 | 3.1501 | air |  |
| 30 | 119.6722 | 4.4866 | 1.804 / 46.58 | element 17 |
| 31 | -39.0911 | d31 | air |  |
| 32 | 57.472 | 3.4255 | 1.59282 / 68.62 | element 18 |
| 33 | -98.8181 | d33 | air |  |
| 34 | 27.9591 | 6.3499 | 1.53172 / 48.84 | element 19 |
| 35 | 17.0655 | 7.5263 | air |  |
| 36 | -14.1708 | 0.8004 | 1.80518 / 25.46 | element 20 |
| 37 | -153.6219 | 3.9893 | 1.59282 / 68.62 | cemented, element 21 |
| 38 | -18.0996 | 0.4698 | air |  |
| 39 | 231.2852 | 5.028 | 1.497 / 81.61 | element 22 |
| 40 | -23.8103 | 13.5088 | air |  |
| 41 | 56.5133 | 4.6204 | 1.92286 / 20.88 | element 23 |
| 42 | -221.6457 | 18 | air |  |
| 43 | infinity | 25 | 1.51633 / 64.14 | element 24 |
| 44 | infinity | d44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.21926668 | 5.0626707E-04 | 1.6103375E-05 | -1.007271E-06 | 1.3222393E-08 | 3.4737245E-10 | -1.2209684E-11 | 1.2071604E-14 | 4.6743246E-15 | -6.0606541E-17 | -5.6706833E-19 | 1.7763175E-20 | -5.1171832E-23 | -1.6175591E-24 | 1.227253E-26 |
| 2 | -15.999999 | 8.8072819E-04 | -1.3897599E-04 | 2.6709176E-05 | -3.5617157E-06 | 3.3040648E-07 | -2.1806072E-08 | 1.0429808E-09 | -3.6571592E-11 | 9.4105102E-13 | -1.7565399E-14 | 2.3130647E-16 | -2.0358949E-18 | 1.0741641E-20 | -2.5676738E-23 |
| 20 | -14.173453 | -1.9339387E-05 | 4.8772739E-05 | -5.9439168E-06 | 4.9262414E-07 | -9.3079642E-08 | 1.0360664E-08 | -5.5165077E-10 | 7.6986592E-12 | 3.3623293E-13 | 1.664854E-14 | -2.9138561E-15 | 1.14413E-16 | -1.6755216E-18 | 5.5284488E-21 |
| 21 | -10.9448103 | -2.0392881E-05 | 6.2310992E-05 | -2.5909988E-06 | -3.203685E-07 | 2.9396419E-08 | -1.5502355E-09 | 8.3753978E-11 | -2.7933783E-12 | 1.1632538E-14 | 2.1671925E-16 | 1.3966919E-16 | -7.0853547E-18 | 1.3092978E-19 | -9.2752891E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -5.1 | mm | 0.015 | printed | Example 15, tables 57A to 59 in text.md |
| f_2 | focal length | position 2 | -5.35 | mm | 0.016 | printed | Example 15, tables 57A to 59 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 0.7901 | mm | 0.07 | printed | Example 15, tables 57A to 59 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 0.7901 | mm | 0.07 | printed | Example 15, tables 57A to 59 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: KA of surface 2 is printed 1.4999999E+01 and taken as -1.4999999E+01, as in
  example 16 (-1.5000000E+01). As printed no sharp picture forms off the axis. The table here has K
  = KA - 1.
- The focal length is negative because of the picture inside the lens. The patent prints it without
  sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
