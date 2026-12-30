# Wide projection lens with intermediate picture

- lens: US12684097B2/example-1
- source: US12684097B2
- example: Example 1, tables 1A to 3 in text.md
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

| position | focal length | F-number | half field (deg) | d31 | d33 | d39 | d45 |
|---|---|---|---|---|---|---|---|
| 1 | -7.71 | 1.88 | 67.5 | 8.01 | 6.28 | 39.32 | 0.0267 |
| 2 | -8.1 | 1.9 | 66.5 | 0.96 | 11.34 | 41.31 | 0.0267 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.5419 | 4.4999 | 1.53097 / 55.61 | element 1, asphere |
| 2 | -58.8569 | 12.3907 | air | asphere |
| 3 | 103.3005 | 1.9991 | 1.91082 / 35.25 | element 2 |
| 4 | 27.7503 | 8.8653 | air |  |
| 5 | 52.7 | 1.5 | 1.804 / 46.53 | element 3 |
| 6 | 23.6826 | 22.8114 | air |  |
| 7 | -33.9122 | 3.2592 | 1.7888 / 28.43 | element 4 |
| 8 | -30.4462 | 5.1537 | air |  |
| 9 | -27.8562 | 5.0438 | 1.71299 / 53.87 | element 5 |
| 10 | -41.3529 | 7.9952 | air |  |
| 11 | -32.1152 | 4.5682 | 1.62299 / 58.16 | element 6 |
| 12 | -29.162 | 0.4991 | air |  |
| 13 | 196.3512 | 4.6268 | 1.80809 / 22.76 | element 7 |
| 14 | -199.3536 | 57.0001 | air |  |
| 15 | 71.419 | 11.1536 | 1.497 / 81.61 | element 8 |
| 16 | -123.8423 | 17.843 | air |  |
| 17 | 74.172 | 14.9585 | 1.60311 / 60.64 | element 9 |
| 18 | -49.17 | 1.3995 | 1.84666 / 23.78 | cemented, element 10 |
| 19 | 38.9147 | 14.7375 | 1.497 / 81.61 | cemented, element 11 |
| 20 | -96.6568 | 13.7626 | air |  |
| 21 | -78.5681 | 7.9997 | 1.51633 / 64.06 | element 12, asphere |
| 22 | -49.9998 | 28.6074 | air | asphere |
| 23 | 191.4998 | 8.8537 | 1.80518 / 25.46 | element 13 |
| 24 | -228.4771 | 119.7207 | air |  |
| 25 | 288.9569 | 12.6492 | 1.804 / 46.53 | element 14 |
| 26 | -119.4161 | 14.7003 | air |  |
| 27 | -58.8035 | 10.9739 | 1.5927 / 35.31 | element 15 |
| 28 | 3605.1093 | 16.9993 | 1.72916 / 54.68 | cemented, element 16 |
| 29 | -74.9311 | 81.9994 | air |  |
| 30 | -56.2134 | 1.8727 | 1.8061 / 40.93 | element 17 |
| 31 | -93.986 | d31 | air |  |
| 32 | 259.394 | 3.8639 | 1.60311 / 60.64 | element 18 |
| 33 | -139.8933 | d33 | air |  |
| 34 | -60.4527 | 1.0005 | 1.7888 / 28.43 | element 19 |
| 35 | 83.6088 | 0.0832 | air |  |
| 36 | 87.1296 | 6.2753 | 1.53775 / 74.7 | element 20 |
| 37 | -86.5927 | 0.2004 | air |  |
| 38 | 107.8251 | 6.7513 | 1.497 / 81.61 | element 21 |
| 39 | -81.0408 | d39 | air |  |
| 40 | 76.3953 | 5.8889 | 1.94595 / 17.98 | element 22 |
| 41 | 435.5606 | 0.4088 | air |  |
| 42 | 240.089 | 3.6796 | 1.59522 / 67.73 | element 23 |
| 43 | infinity | 21 | air |  |
| 44 | infinity | 42.8 | 1.51633 / 64.14 | element 24 |
| 45 | infinity | d45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.81835923 | -3.2907002E-04 | 1.3407467E-04 | -5.2147692E-06 | -6.8258706E-08 | 9.5236293E-09 | -1.302767E-10 | -7.0167724E-12 | 2.2586853E-13 | 1.3588532E-15 | -1.4052287E-16 | 9.7724142E-19 | 4.0615983E-20 | -6.3205135E-22 | -4.2959072E-24 | 1.3859018E-25 | -2.8294093E-28 | -1.0914185E-29 | 6.7719646E-32 |
| 2 | -0.08751625 | -3.2102275E-05 | 5.9360715E-05 | 4.8391932E-07 | -2.0332887E-07 | 3.5355079E-09 | 2.3284095E-10 | -6.7791415E-12 | -1.5302879E-13 | 6.7060751E-15 | 3.6470034E-17 | -3.5171955E-18 | 7.4699393E-21 | 1.0531716E-21 | -6.9989123E-24 | -1.63E-25 | 1.5380036E-27 | 1.0515582E-29 | -1.1955531E-31 |
| 21 | 0 | -1.1451863E-04 | 3.2426511E-05 | -1.0848038E-06 | -1.9583333E-07 | 2.4005054E-08 | -6.8789495E-10 | -3.7890773E-11 | 2.1346002E-12 | 5.3737594E-14 | -4.5431537E-15 | -1.9724367E-17 | 4.8317227E-18 | -1.1052839E-20 | -2.9437283E-21 | 1.2622318E-23 | 9.4097066E-25 | -2.5650597E-27 | -1.3484953E-28 |
| 22 | 0 | -3.1275295E-05 | 1.9657506E-05 | 8.2883073E-07 | -1.9073492E-07 | 1.0107983E-08 | 1.8116416E-10 | -3.840098E-11 | 6.8197347E-13 | 5.9697187E-14 | -2.0547113E-15 | -4.6123843E-17 | 2.3892916E-18 | 1.7338513E-20 | -1.4348746E-21 | -2.4522782E-24 | 4.4322202E-25 | -2.8680892E-29 | -5.616806E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -7.71 | mm | 0.023 | printed | Example 1, tables 1A to 3 in text.md |
| f_2 | focal length | position 2 | -8.1 | mm | 0.024 | printed | Example 1, tables 1A to 3 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 0.0267 | mm | 0.07 | printed | Example 1, tables 1A to 3 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 0.0267 | mm | 0.07 | printed | Example 1, tables 1A to 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is negative because of the picture inside the lens. The patent prints it without
  sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
