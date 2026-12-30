# Wide projection lens with intermediate picture

- lens: US12684097B2/example-3
- source: US12684097B2
- example: Example 3, tables 9A to 11 in text.md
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

| position | focal length | F-number | half field (deg) | d31 | d33 | d41 | d47 |
|---|---|---|---|---|---|---|---|
| 1 | -7.41 | 1.91 | 61.2 | 35.45 | 7.66 | 21.27 | 0.198 |
| 2 | -8.16 | 1.95 | 58.9 | 28.79 | 9.85 | 25.73 | 0.198 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.6306 | 5.9995 | 1.53158 / 55.08 | element 1, asphere |
| 2 | -46.7138 | 8.3043 | air | asphere |
| 3 | 77.1557 | 1.7008 | 1.71299 / 53.87 | element 2 |
| 4 | 16.8898 | 10.3393 | air |  |
| 5 | -82.9618 | 8.5322 | 1.62299 / 58.16 | element 3 |
| 6 | 93.5141 | 0.2001 | air |  |
| 7 | 31.1489 | 15.0001 | 1.65412 / 39.68 | element 4 |
| 8 | -31.4714 | 0.9177 | air |  |
| 9 | -18.1243 | 6.6216 | 1.84666 / 23.78 | element 5 |
| 10 | 150.093 | 1.3671 | air |  |
| 11 | -57.3936 | 5.3613 | 1.58913 / 61.13 | element 6 |
| 12 | -20.3653 | 0.1994 | air |  |
| 13 | 58.8919 | 8.1242 | 1.497 / 81.61 | element 7 |
| 14 | -29.206 | 0.7957 | air |  |
| 15 | 72.9576 | 10.8371 | 1.43875 / 94.66 | element 8 |
| 16 | -25.3052 | 1.3501 | 1.84666 / 23.78 | cemented, element 9 |
| 17 | -63.2838 | 17.8309 | air |  |
| 18 | 60.1968 | 7.5705 | 1.84666 / 23.78 | element 10 |
| 19 | -187.5696 | 0.2 | air |  |
| 20 | 23.1521 | 7.5293 | 1.834 / 37.21 | element 11 |
| 21 | 38.5342 | 4.7964 | air |  |
| 22 | -525.6254 | 1.6994 | 1.84666 / 23.78 | element 12 |
| 23 | 33.0512 | 15.2132 | air |  |
| 24 | -20.6732 | 4.7443 | 1.58913 / 61.13 | element 13 |
| 25 | -1085.7781 | 4.2028 | air |  |
| 26 | -47.194 | 14.9991 | 1.84666 / 23.78 | element 14 |
| 27 | -31.8171 | 0.1996 | air |  |
| 28 | 63.0329 | 10.272 | 1.83481 / 42.72 | element 15 |
| 29 | -204.2807 | 10.8859 | air |  |
| 30 | 40.2281 | 4.9994 | 1.84666 / 23.78 | element 16 |
| 31 | 28.5239 | d31 | air |  |
| 32 | 43.2056 | 4.0135 | 1.8 / 29.84 | element 17 |
| 33 | -13328.412 | d33 | air |  |
| 34 | 28.0868 | 1.501 | 1.84666 / 23.78 | element 18 |
| 35 | 19.6792 | 8.9543 | air |  |
| 36 | -20.8211 | 2.4642 | 1.84666 / 23.18 | element 19 |
| 37 | 88.5678 | 0.1683 | air |  |
| 38 | 107.2229 | 5.998 | 1.497 / 81.61 | element 20 |
| 39 | -25.379 | 0.2001 | air |  |
| 40 | 85.4617 | 7.7044 | 1.497 / 81.61 | element 21 |
| 41 | -30.8769 | d41 | air |  |
| 42 | -368.9721 | 2.0214 | 1.89286 / 20.36 | element 22 |
| 43 | -281.4992 | 0.2 | air |  |
| 44 | 94.4011 | 4.6018 | 1.89286 / 20.36 | element 23 |
| 45 | -161.4345 | 16.995 | air |  |
| 46 | infinity | 39.605 | 1.5168 / 64.2 | element 24 |
| 47 | infinity | d47 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.88691446 | -6.5894103E-04 | 3.1034568E-04 | -1.9110306E-05 | 2.0244148E-08 | 4.9481902E-08 | -1.7498557E-09 | -3.89194E-11 | 3.5467125E-12 | -2.5590642E-14 | -3.0689086E-15 | 6.5810233E-17 | 1.1710144E-18 | -4.686957E-20 | -4.6096753E-23 | 1.5156573E-23 | -9.443086E-26 | -1.9058195E-27 | 1.9666672E-29 |
| 2 | 0.3937797 | -4.2818965E-04 | 2.1842204E-04 | -8.025752E-06 | -5.7183488E-07 | 5.013139E-08 | -3.4559098E-10 | -8.5455255E-11 | 2.4193437E-12 | 6.4276902E-14 | -3.631693E-15 | -3.3108809E-19 | 2.4430492E-18 | -2.7216684E-20 | -7.5243744E-22 | 1.5645048E-23 | 4.1267533E-26 | -2.7688587E-27 | 1.646501E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -7.41 | mm | 0.022 | printed | Example 3, tables 9A to 11 in text.md |
| f_2 | focal length | position 2 | -8.16 | mm | 0.024 | printed | Example 3, tables 9A to 11 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 0.198 | mm | 0.07 | printed | Example 3, tables 9A to 11 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 0.198 | mm | 0.07 | printed | Example 3, tables 9A to 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is negative because of the picture inside the lens. The patent prints it without
  sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
