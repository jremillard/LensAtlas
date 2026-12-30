# Wide projection zoom with an intermediate image, 7.22 to 7.72 mm, example 1

- lens: US12481137B2/example-1
- source: US12481137B2
- example: Tables 1 to 4 in text.md
- type: projection lens
- elements: 28
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Zoom lens for projectors with a real image between its front and rear part, 28 elements, picture
angle 134 degrees. By Panasonic Intellectual Property Management Co., Ltd., from the patent "Optical
system, image projection apparatus, and imaging apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1100 from surface 1.
- Stop: surface 45.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 17.265.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d32 | d34 | d36 | d42 | d47 | d59 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -7.2198 | 2.0259 | 67 | 5.4491 | 9.3254 | 76.8535 | 2.0076 | 19.588 | 1.01142 |
| 2 | -7.449 | 2.00781 | 66.31 | 4.6995 | 9.6493 | 74.297 | 6.2752 | 18.3026 | 1.01655 |
| 3 | -7.7203 | 1.98875 | 65.5 | 3.7601 | 10.0398 | 71.5047 | 10.9585 | 16.9605 | 1.02348 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.5264 | 9.9579 | 1.5094 / 56.5 | element 1, asphere |
| 2 | 35.2607 | 22.3846 | air | asphere |
| 3 | 80.7775 | 3.5446 | 1.72916 / 54.7 | element 2 |
| 4 | 36.6353 | 9.487 | air |  |
| 5 | 62.5207 | 2.5 | 1.8348 / 42.7 | element 3 |
| 6 | 27.6731 | 21.997 | air |  |
| 7 | -70.1591 | 8.219 | 1.8042 / 46.5 | element 4 |
| 8 | 594.6948 | 1.3394 | air |  |
| 9 | 124.6402 | 5.548 | 1.8042 / 46.5 | element 5 |
| 10 | -72.6213 | 12.4959 | air |  |
| 11 | -26.3161 | 9.3128 | 1.51633 / 64.1 | element 6, asphere |
| 12 | -19.6019 | 0.2 | air | asphere |
| 13 | -98.6078 | 7.0989 | 1.497 / 81.6 | element 7 |
| 14 | -26.0363 | 1.6282 | air |  |
| 15 | -30.523 | 2.5 | 1.86966 / 20 | element 8 |
| 16 | 462.485 | 1.1829 | air |  |
| 17 | -1029.0834 | 11.2167 | 1.497 / 81.6 | element 9 |
| 18 | -32.78 | 5.0602 | air |  |
| 19 | 97.1052 | 10.5807 | 1.497 / 81.6 | element 10 |
| 20 | -116.9086 | 0.2 | air |  |
| 21 | 1514.5383 | 2.5 | 1.69895 / 30 | element 11 |
| 22 | 112.8129 | 44.4317 | air |  |
| 23 | 182.0588 | 11.7047 | 1.92286 / 20.9 | element 12 |
| 24 | -210.3722 | 0.2 | air |  |
| 25 | 48.6107 | 8.962 | 1.92286 / 20.9 | element 13 |
| 26 | 62.6661 | 0.2 | air |  |
| 27 | 45.1954 | 9.3613 | 1.92286 / 20.9 | element 14 |
| 28 | 56.6265 | 8.7146 | air |  |
| 29 | 231.842 | 3.4929 | 1.8042 / 46.5 | element 15 |
| 30 | 53.1519 | 31.1312 | air |  |
| 31 | -42.1971 | 11 | 1.92286 / 20.9 | element 16 |
| 32 | -44.8182 | d32 | air |  |
| 33 | -66.0325 | 10.9881 | 1.738 / 32.3 | element 17 |
| 34 | 105.9707 | d34 | air |  |
| 35 | -195.8925 | 9.9652 | 1.86966 / 20 | element 18 |
| 36 | -51.8173 | d36 | air |  |
| 37 | 787.2131 | 15 | 1.59282 / 68.6 | element 19 |
| 38 | -62.2367 | 4.3015 | air |  |
| 39 | -64.0319 | 2 | 1.5927 / 35.3 | element 20 |
| 40 | -221.3221 | 0.2 | air |  |
| 41 | 170.8487 | 4.6426 | 1.497 / 81.6 | element 21 |
| 42 | -170.8487 | d42 | air |  |
| 43 | 39.4646 | 5.4798 | 1.5927 / 35.3 | element 22 |
| 44 | 100.3976 | 3.0994 | air |  |
| 45 | infinity | 5.2289 | air | stop |
| 46 | 79.8946 | 1.5 | 1.51633 / 64.1 | element 23 |
| 47 | 29.2549 | d47 | air |  |
| 48 | -47.2073 | 1.5 | 1.738 / 32.3 | element 24 |
| 49 | 75.8606 | 2.9834 | air |  |
| 50 | 261.0024 | 5.8155 | 1.437 / 95.1 | element 25 |
| 51 | -50.0564 | 1 | air |  |
| 52 | 70.7116 | 8.6575 | 1.497 / 81.6 | element 26 |
| 53 | -91.0729 | 7.7424 | air |  |
| 54 | 54.1499 | 2.5 | 1.673 / 38.3 | element 27 |
| 55 | 39.0721 | 3.0653 | air |  |
| 56 | 44.6094 | 20.6151 | 1.437 / 95.1 | element 28 |
| 57 | -65.2606 | 15.56 | air |  |
| 58 | infinity | 41.779 | 1.5168 / 64.2 | plane plate |
| 59 | infinity | d59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.3982E-05 | -1.51102E-07 | -4.58997E-08 | 1.59795E-09 | -1.70289E-11 | -4.8339E-14 | 2.30699E-15 | -1.29896E-17 |
| 2 | -0.796856 | 7.17508E-05 | -4.26012E-06 | 3.28783E-09 | 8.82707E-11 | -4.4175E-14 | 3.6055E-14 | 3.79852E-16 | -1.13853E-17 |
| 11 | 0 | 0 | -2.0296E-05 | 0 | -3.69442E-08 | 0 | -1.54744E-10 | 0 | -9.62371E-13 |
| 12 | 0 | 0 | 4.14867E-06 | 0 | 6.06723E-09 | 0 | -2.46057E-12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -7.2198 | mm | 0.0072 | printed | Tables 1 to 4 in text.md |
| f_2 | focal length | position 2 | -7.449 | mm | 0.0074 | printed | Tables 1 to 4 in text.md |
| f_3 | focal length | position 3 | -7.7203 | mm | 0.0077 | printed | Tables 1 to 4 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 1.01142 | mm | 0.05 | printed | Tables 1 to 4 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 1.01655 | mm | 0.05 | printed | Tables 1 to 4 in text.md |
| image_3 | distance of the image from the last surface | position 3 | 1.02348 | mm | 0.05 | printed | Tables 1 to 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focus (short / long end), object distance 710 / 762 mm d22 = 45.1039 / 44.9532, d30 = 32.6985 /
  32.3698, d32 = 3.2095 / 2.0000; 2842 / 3048 mm d22 = 43.5563 / 43.6180, d30 = 29.1661 / 29.1908,
  d32 = 8.2896 / 6.5141.
- The negative focal length comes from the intermediate image.
- The table was read by an AI from the text of the patent and traced before it was taken.
