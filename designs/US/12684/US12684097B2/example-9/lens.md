# Wide projection lens with intermediate picture

- lens: US12684097B2/example-9
- source: US12684097B2
- example: Example 9, tables 33A to 35 in text.md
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
| 1 | -7.71 | 1.91 | 67.5 | 7.49 | 5.03 | 39.19 | 0.0301 |
| 2 | -8.1 | 1.96 | 66.5 | 1.63 | 8.87 | 41.21 | 0.0301 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.9404 | 4.5007 | 1.53097 / 55.61 | element 1, asphere |
| 2 | -60.0953 | 12.6346 | air | asphere |
| 3 | 100.6651 | 1.9991 | 1.91082 / 35.25 | element 2 |
| 4 | 27.7067 | 8.8282 | air |  |
| 5 | 52.2511 | 1.8779 | 1.804 / 46.53 | element 3 |
| 6 | 23.3682 | 22.5232 | air |  |
| 7 | -34.903 | 3.7499 | 1.7888 / 28.43 | element 4 |
| 8 | -31.1911 | 5.2433 | air |  |
| 9 | -28.3494 | 4.5698 | 1.71299 / 53.87 | element 5 |
| 10 | -42.28 | 8.1936 | air |  |
| 11 | -31.9832 | 4.5251 | 1.62299 / 58.16 | element 6 |
| 12 | -28.9117 | 0.4991 | air |  |
| 13 | 214.9795 | 4.6012 | 1.80809 / 22.76 | element 7 |
| 14 | -187.8992 | 57.5074 | air |  |
| 15 | 72.5312 | 12.3648 | 1.497 / 81.61 | element 8 |
| 16 | -117.9602 | 18.2286 | air |  |
| 17 | 76.0673 | 15.2595 | 1.60311 / 60.64 | element 9 |
| 18 | -47.5909 | 1.4003 | 1.84666 / 23.78 | cemented, element 10 |
| 19 | 40.352 | 16.1237 | 1.497 / 81.61 | cemented, element 11 |
| 20 | -85.0845 | 9.6987 | air |  |
| 21 | -70.7541 | 8.0009 | 1.51633 / 64.06 | element 12, asphere |
| 22 | -50.0375 | 30.8403 | air | asphere |
| 23 | 169.8434 | 8.3237 | 1.80518 / 25.46 | element 13 |
| 24 | -333.8444 | 119.2496 | air |  |
| 25 | 271.9779 | 12.5631 | 1.804 / 46.53 | element 14 |
| 26 | -122.5999 | 14.3419 | air |  |
| 27 | -59.6127 | 10.9728 | 1.5927 / 35.31 | element 15 |
| 28 | -39102.4957 | 16.819 | 1.72916 / 54.68 | cemented, element 16 |
| 29 | -75.6151 | 85.7198 | air |  |
| 30 | -54.586 | 1.6986 | 1.8061 / 40.93 | element 17 |
| 31 | -97.4347 | d31 | air |  |
| 32 | 228.7789 | 4.047 | 1.60311 / 60.64 | element 18 |
| 33 | -114.9233 | d33 | air |  |
| 34 | -61.6554 | 0.9991 | 1.7888 / 28.43 | element 19 |
| 35 | 75.3388 | 0.0808 | air |  |
| 36 | 77.9902 | 6.666 | 1.53775 / 74.7 | element 20 |
| 37 | -84.4693 | 0.1991 | air |  |
| 38 | 93.0401 | 7.0207 | 1.497 / 81.61 | element 21 |
| 39 | -86.84 | d39 | air |  |
| 40 | 78.3184 | 6.4841 | 1.94595 / 17.98 | element 22 |
| 41 | infinity | 21 | air |  |
| 42 | infinity | 42.8 | 1.51633 / 64.14 | element 23 |
| 43 | infinity | d43 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.81391784 | -2.8936816E-04 | 1.279498E-04 | -5.0133951E-06 | -5.9866291E-08 | 8.8691765E-09 | -1.2644848E-10 | -6.3247711E-12 | 2.0939799E-13 | 1.1050401E-15 | -1.2697634E-16 | 9.3349335E-19 | 3.578895E-20 | -5.7205263E-22 | -3.6266843E-24 | 1.2231076E-25 | -2.6665566E-28 | -9.4411509E-30 | 5.8944135E-32 |
| 2 | 0.0179895 | 4.1623046E-06 | 5.641624E-05 | 3.1467105E-07 | -1.8118949E-07 | 3.3079409E-09 | 1.9778842E-10 | -5.9651361E-12 | -1.2457572E-13 | 5.7027521E-15 | 2.6695282E-17 | -2.9095336E-18 | 7.4903683E-21 | 8.4961232E-22 | -5.90508E-24 | -1.2830907E-25 | 1.2410587E-27 | 8.0813372E-30 | -9.348871E-32 |
| 21 | 0 | -9.0742884E-05 | 2.7314424E-05 | -7.4319044E-07 | -1.6638597E-07 | 1.9305555E-08 | -5.7250326E-10 | -2.7007812E-11 | 1.6384585E-12 | 3.5607132E-14 | -3.3380393E-15 | -8.0006335E-18 | 3.38904E-18 | -1.2245202E-20 | -1.9741633E-21 | 1.0230275E-23 | 6.0239946E-25 | -1.9126804E-27 | -8.3011777E-29 |
| 22 | 0 | -1.289731E-05 | 1.7124061E-05 | 6.053815E-07 | -1.3500811E-07 | 7.3910737E-09 | 6.9100668E-11 | -2.4933814E-11 | 5.8535011E-13 | 3.4810046E-14 | -1.477946E-15 | -2.3089753E-17 | 1.5950454E-18 | 6.1963265E-21 | -9.0906372E-22 | 1.491322E-25 | 2.6919663E-25 | -2.4535051E-28 | -3.2943196E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -7.71 | mm | 0.023 | printed | Example 9, tables 33A to 35 in text.md |
| f_2 | focal length | position 2 | -8.1 | mm | 0.024 | printed | Example 9, tables 33A to 35 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 0.0301 | mm | 0.07 | printed | Example 9, tables 33A to 35 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 0.0301 | mm | 0.07 | printed | Example 9, tables 33A to 35 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is negative because of the picture inside the lens. The patent prints it without
  sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
