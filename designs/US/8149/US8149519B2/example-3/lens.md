# Zoom lens, 21 elements, 35.05 to 70.3 mm

- lens: US8149519B2/example-3
- source: US8149519B2
- example: Example 3, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.05 to 70.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panavision International, L.P. from the patent "High-speed zoom lens". It has 21
elements. The focal length is 35.05 to 70.3 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 26.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d17 | d25 | d39 |
|---|---|---|---|---|
| 1 | 35.05 | 2.66886 | 33.79186 | 41.9556 |
| 2 | 47.6 | 11.27 | 19.70349 | 47.37693 |
| 3 | 70.3 | 17.98887 | 2.03943 | 58.22495 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.30739 | 2.1 | 1.48915 / 70.1 | element 1 |
| 2 | 44.95907 | 14.7 | air |  |
| 3 | -101.79557 | 3.477 | 1.85504 / 23.64 | element 2 |
| 4 | -60.07309 | 1.07 | air |  |
| 5 | 106.06539 | 1.25 | 1.77621 / 49.3 | element 3 |
| 6 | 25.21041 | 6.93 | 1.85504 / 23.64 | element 4 |
| 7 | 55.59505 | 6.549983 | air |  |
| 8 | -39.84672 | 1.35 | 1.84106 / 36.8 | element 5 |
| 9 | -53.45983 | 1.92 | 1.85504 / 23.64 | element 6 |
| 10 | -300.04283 | 1.082732 | air |  |
| 11 | 126.31367 | 4.55 | 1.80811 / 46.3 | element 7 |
| 12 | -74.12813 | 0.2 | air |  |
| 13 | 112.06933 | 1.5 | 1.81266 / 25.16 | element 8 |
| 14 | 29.93921 | 7.965813 | 1.69401 / 54.6 | element 9 |
| 15 | -211.28724 | 0.2 | air |  |
| 16 | 62.06183 | 3.557548 | 1.62033 / 63.0 | element 10 |
| 17 | 179.49893 | d17 | air |  |
| 18 | infinity | 0.734711 | air |  |
| 19 | -116.75407 | 1.5 | 1.70557 / 41.0 | element 11 |
| 20 | 51.00188 | 5.248929 | air |  |
| 21 | -35.55880 | 1.5 | 1.60520 / 65.1 | element 12 |
| 22 | 95.94345 | 5.026969 | 1.85500 / 23.69 | element 13 |
| 23 | -79.51999 | 0.955 | air |  |
| 24 | -215.30935 | 1.4 | 1.81266 / 25.16 | element 14 |
| 25 | -1415.89104 | d25 | air |  |
| 26 | infinity | 0.77338 | air | stop |
| 27 | 1170.99064 | 3.87 | 1.49845 / 81.0 | element 15 |
| 28 | -51.65884 | 0.137 | air |  |
| 29 | 109.27259 | 7.3 | 1.49845 / 81.0 | element 16 |
| 30 | -36.65351 | 1.5 | 1.80642 / 34.7 | element 17 |
| 31 | -140.09290 | 0.147 | air |  |
| 32 | 40.52229 | 4.3 | 1.49845 / 81.0 | element 18 |
| 33 | 101.45312 | 19.7 | air |  |
| 34 | 73.60271 | 1.35 | 1.72310 / 29.3 | element 19 |
| 35 | 41.46158 | 7.392 | air |  |
| 36 | 128.02039 | 3.8 | 1.88815 / 40.5 | element 20 |
| 37 | -48.22778 | 3.601119 | air |  |
| 38 | -36.88838 | 1.375 | 1.82017 / 46.4 | element 21 |
| 39 | -98.09400 | d39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.05 | mm | 0.14 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 47.6 | mm | 0.19 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 70.3 | mm | 0.281 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, none, 27, 28, 29, 30, 31,
  32, 33, 34, 35, 36, 37, 38, 39.
