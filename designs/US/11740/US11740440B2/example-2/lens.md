# Miniature camera lens, 7 elements, 4.78 mm, f/1.65

- lens: US11740440B2/example-2
- source: US11740440B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.78
- f_number: 1.65
- half_field_deg: 39.35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 4.78 mm at f/1.65, with a
half field of 39.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.05575 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 2.0038 | 0.8292 | 1.545 / 56.1 | element 1, asphere |
| 3 | 10.6672 | 0.1115 | air | asphere |
| 4 | 6.8828 | 0.22 | 1.678 / 19.2 | element 2, asphere |
| 5 | 3.5437 | 0.3914 | air | asphere |
| 6 | 17.2405 | 0.4683 | 1.545 / 56.1 | element 3, asphere |
| 7 | 29.6974 | 0.2088 | air | asphere |
| 8 | 9.6988 | 0.295 | 1.667 / 20.4 | element 4, asphere |
| 9 | 9.4856 | 0.3915 | air | asphere |
| 10 | -6.824 | 0.613 | 1.545 / 56.1 | element 5, asphere |
| 11 | -1.8681 | 0.03 | air | asphere |
| 12 | -50.4276 | 0.5112 | 1.545 / 56.1 | element 6, asphere |
| 13 | -12.6314 | 0.4309 | air | asphere |
| 14 | -4.9035 | 0.43 | 1.545 / 56.1 | element 7, asphere |
| 15 | 2.4672 | 0.1292 | air | asphere |
| 16 | infinity | 0.11 | 1.519 / 64.2 |  |
| 17 | infinity | 0.72 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.81403 | 0.018458 | -0.01587 | 0.040524 | -0.05141 | 0.039216 | -0.01782 | 0.004452 | -0.0005 | 0 |
| 3 | -28.9884 | -0.02351 | -0.02064 | 0.124027 | -0.20592 | 0.182963 | -0.09391 | 0.026117 | -0.00306 | 0 |
| 4 | 1.796376 | -0.07504 | 0.01795 | 0.161118 | -0.31503 | 0.303122 | -0.16438 | 0.048212 | -0.00592 | 0 |
| 5 | -1.46222 | -0.04309 | -0.00873 | 0.218095 | -0.4317 | 0.454673 | -0.27134 | 0.086303 | -0.0109 | 0 |
| 6 | 0 | -0.052 | 0.06265 | -0.19937 | 0.355711 | -0.40542 | 0.2758 | -0.10205 | 0.01585 | 0 |
| 7 | 0 | -0.08525 | 0.064392 | -0.08459 | 0.044685 | 0.006742 | -0.02712 | 0.015498 | -0.00299 | 0 |
| 8 | -7.50001 | -0.16399 | 0.084469 | -0.08276 | 0.015417 | 0.061135 | -0.07142 | 0.032225 | -0.00529 | 0 |
| 9 | -43.3425 | -0.1266 | 0.069772 | -0.07553 | 0.051084 | -0.01523 | -0.00117 | 0.001736 | -0.00026 | 0 |
| 10 | -35.8472 | -0.06738 | 0.092799 | -0.10368 | 0.066192 | -0.02429 | 0.004609 | -0.00033 | -2.2E-06 | 0 |
| 11 | -1.46337 | 0.028986 | -0.03645 | 0.033498 | -0.01976 | 0.00718 | -0.00146 | 0.000152 | -6.2E-06 | 0 |
| 12 | 7.571482 | 0.093447 | -0.13638 | 0.088737 | -0.03529 | 0.008254 | -0.00109 | 7.54E-05 | -2.1E-06 | 0 |
| 13 | 7.072576 | 0.109022 | -0.13757 | 0.074103 | -0.02415 | 0.004937 | -0.00061 | 4.13E-05 | -1.2E-06 | 0 |
| 14 | -2.95923 | -0.02983 | -0.04958 | 0.034186 | -0.00928 | 0.001372 | -0.00012 | 5.42E-06 | -1.1E-07 | 0 |
| 15 | -1.24296 | -0.11909 | 0.039373 | -0.00957 | 0.001829 | -0.00027 | 2.93E-05 | -2E-06 | 8.13E-08 | -1.4E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.78 | mm | 0.0191 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent says only that it is between the first and the second lens.
- The terms A16 to A20 were missing, and A4 of surface 15 was wrong. All terms are now those of the
  patent.
