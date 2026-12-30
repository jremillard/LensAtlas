# Anamorphic projection lens, wide pictures from a narrower display, example 2

- lens: US8801197B2/example-2
- source: US8801197B2
- example: Table 2 in text.md
- type: anamorphic projection lens
- elements: 25
- surfaces: sphere, even asphere, cylinder
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens that stretches the picture sideways: a front group, a group of cylinder lenses that
act up and down only, and a rear group. Zoom lens. By Seiko Epson Corporation, from the patent
"Projection optical system and projector including the same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 20.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | d11 | d14 | d17 | d19 | d20 | d28 | d44 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.8461 | 2840.092357 | 21.94533551 | 22.66871845 | 0.9514 | 13.05694982 | 23.90858028 | 0.300782631 | 54.566 |
| 2 | 37.4961 | 3705.083243 | 4.033021583 | 24.83138591 | 16.0128 | 4.159160268 | 19.10336947 | 0.445192663 | 54.566 |
| 3 | 46.1498 | 4573.445715 | 0.797921914 | 15.97935075 | 25.9446 | 0.972444401 | 8.781874307 | 0.1 | 54.566 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 48.1426 | 5.587 | 1.492 / 57.2 | element 1, asphere |
| 2 | even asphere | 18.7298 | 18.0918 | air | asphere |
| 3 | sphere | -61.4397 | 1.0164 | 1.799641 / 45.0211 | element 2 |
| 4 | sphere | 57.2284 | 3.0088 | air |  |
| 5 | sphere | 188.5961 | 1 | 1.834807 / 42.7137 | element 3 |
| 6 | sphere | 65.247 | 0.7237 | air |  |
| 7 | sphere | 79.457 | 12.9907 | 1.696954 / 30.3401 | element 4 |
| 8 | sphere | -32.5509 | 1 | 1.718499 / 52.6456 | cemented, element 5 |
| 9 | sphere | -114.1495 | 19.2755 | air |  |
| 10 | sphere | 91.7563 | 9.7545 | 1.726244 / 37.6791 | element 6 |
| 11 | sphere | -129.0895 | d11 | air |  |
| 12 | sphere | 47.599 | 11.4023 | 1.84666 / 23.7779 | element 7 |
| 13 | sphere | 25.5553 | 8.078 | 1.63211 / 36.1238 | cemented, element 8 |
| 14 | sphere | 56.7294 | d14 | air |  |
| 15 | sphere | 58.1855 | 1 | 1.845962 / 24.4068 | element 9 |
| 16 | sphere | 31.9556 | 5.9328 | 1.496999 / 81.5459 | cemented, element 10 |
| 17 | sphere | -126.0118 | d17 | air |  |
| 18 | sphere | -77.0021 | 1.248 | 1.771382 / 47.2405 | element 11 |
| 19 | sphere | 102.3377 | d19 | air |  |
| 20 | sphere | infinity | d20 | air | stop |
| 21 | sphere | 44.1983 | 7.9303 | 1.831117 / 34.3458 | element 12 |
| 22 | sphere | 27.5124 | 9.832 | 1.497936 / 80.6531 | cemented, element 13 |
| 23 | sphere | -35.2977 | 0.1 | air |  |
| 24 | sphere | -36.7788 | 1 | 1.834011 / 42.1867 | element 14 |
| 25 | sphere | 51.7688 | 12.4354 | 1.497806 / 80.776 | cemented, element 15 |
| 26 | sphere | -22.3155 | 0.2998 | air |  |
| 27 | sphere | -22.0978 | 1 | 1.700259 / 55.0382 | element 16 |
| 28 | sphere | -50.4675 | d28 | air |  |
| 29 | even asphere | -150.8121 | 2.166 | 1.492 / 57.2 | element 17, asphere |
| 30 | even asphere | -88.6508 | 0.1384 | air | asphere |
| 31 | sphere | -163.8661 | 3.9469 | 1.84666 / 23.7779 | element 18 |
| 32 | sphere | -49.7968 | 2 | air |  |
| 33 | cylinder | y: 49.8918, x: infinity | 4.2666 | 1.824945 / 43.3172 | element 19 |
| 34 | cylinder | y: -112.1749, x: infinity | 1 | 1.711955 / 29.562 | cemented, element 20 |
| 35 | cylinder | y: 57.6284, x: infinity | 11.017 | air |  |
| 36 | cylinder | y: 1087.9124, x: infinity | 1.4536 | 1.818062 / 24.6455 | element 21 |
| 37 | cylinder | y: -221.3557, x: infinity | 9.2018 | air |  |
| 38 | cylinder | y: -66.0532, x: infinity | 1 | 1.49947 / 79.6499 | element 22 |
| 39 | cylinder | y: 34.5786, x: infinity | 1.4129 | 1.84666 / 23.7779 | cemented, element 23 |
| 40 | cylinder | y: 41.637, x: infinity | 9 | air |  |
| 41 | even asphere | -23.0306 | 7.3532 | 1.492 / 57.2 | element 24, asphere |
| 42 | even asphere | -26.6339 | 7.0332 | air | asphere |
| 43 | sphere | 528.5619 | 8.9058 | 1.502001 / 77.0309 | element 25 |
| 44 | sphere | -46.4685 | d44 | air |  |
| 45 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.413973515 | -1.5585E-05 | 3.2296E-08 | -3.9285E-11 | 2.6475E-14 | -7.1677E-18 |
| 2 | -0.875469411 | -1.6503E-05 | 3.4477E-08 | 9.7648E-12 | -1.035E-13 | 1.3115E-16 |
| 29 | 10.80935849 | -2.8456E-06 | 6.0952E-09 | -4.2751E-12 | 2.4585E-15 | 0 |
| 30 | -12.3630701 | -6.4096E-06 | 5.6962E-09 | -6.0517E-12 | 4.0954E-15 | 0 |
| 41 | -1.41122022 | -1.4229E-05 | 1.472E-08 | -2.9438E-11 | 1.2667E-13 | -1.3531E-16 |
| 42 | -3.053084979 | -1.7404E-05 | 2.7274E-08 | -3.7481E-11 | 7.3125E-14 | -5.3804E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | distance of the image from the last surface | position 1 | 54.566 | mm | 0.2 | printed | Table 2 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 54.566 | mm | 0.2 | printed | Table 2 in text.md |
| image_3 | distance of the image from the last surface | position 3 | 54.566 | mm | 0.2 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Directions: y is up and down (radius R1 of the patent), x is sideways (R2). The lens table, the
  focal length and the expected values here are for y. By calculation the focal length is 28.8 mm in
  y and 21.4 mm in x, and the picture is enlarged 100 times in y and 135 times in x. (first
  position)
- The last space is the printed one plus the small space that the table prints behind "Image"
  (0.8018 mm). The calculated picture place agrees within 0.2 mm at all three positions.
- In the second state of the lens the cylinder group is taken out of the light; the patent prints no
  numbers for it.
- The patent gives no diameter for the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
