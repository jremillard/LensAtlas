# Zoom lens, 22 elements, 60.2 to 122 mm

- lens: US8149519B2/example-2
- source: US8149519B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 60.2 to 122
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panavision International, L.P. from the patent "High-speed zoom lens". It has 22
elements. The focal length is 60.2 to 122 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 27.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d17 | d26 | d40 | d42 |
|---|---|---|---|---|---|
| 1 | 60.2 | 2.55 | 36.46166 | 1 | 39.87731 |
| 2 | 82.4 | 10.3841 | 21.33113 | 8.29644 | 39.83168 |
| 3 | 122 | 17.84915 | 2.153 | 20.00951 | 39.80673 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.00989 | 3.6 | 1.48915 / 70.1 | element 1 |
| 2 | 97.91684 | 11.521779 | air |  |
| 3 | 174.82077 | 2.87 | 1.69417 / 30.84 | element 2 |
| 4 | 58.50774 | 2.07 | air |  |
| 5 | 57.78757 | 2.78 | 1.85650 / 31.93 | element 3 |
| 6 | 41.43454 | 8.07 | 1.85504 / 23.64 | element 4 |
| 7 | 92.86536 | 6.07 | air |  |
| 8 | -134.67041 | 2.3 | 1.80642 / 34.7 | element 5 |
| 9 | 62.46630 | 7.25 | 1.81265 / 25.24 | element 6 |
| 10 | 292.63351 | 1.77 | air |  |
| 11 | 152.45084 | 6.85 | 1.83945 / 42.5 | element 7 |
| 12 | -310.50003 | 0.2 | air |  |
| 13 | 185.61521 | 2.07 | 1.81265 / 25.24 | element 8 |
| 14 | 44.72770 | 15.5 | 1.69401 / 54.6 | element 9 |
| 15 | -134.85578 | 0.15 | air |  |
| 16 | 77.87823 | 6.2 | 1.62033 / 63.0 | element 10 |
| 17 | 268.46425 | d17 | air |  |
| 18 | infinity | 1.27 | air |  |
| 19 | -228.28379 | 2.07 | 1.80642 / 34.7 | element 11 |
| 20 | 55.00841 | 8.777 | air |  |
| 21 | -58.77152 | 2.02 | 1.60520 / 65.1 | element 12 |
| 22 | 62.16295 | 8.87 | 1.85504 / 23.64 | element 13 |
| 23 | -84.66376 | 1.5 | air |  |
| 24 | -64.96424 | 2 | 1.74341 / 32.03 | element 14 |
| 25 | -426.37180 | 0.140534 | air |  |
| 26 | infinity | d26 | air |  |
| 27 | infinity | 1.8 | air | stop |
| 28 | -2051.32770 | 5.77 | 1.62247 / 63.19 | element 15 |
| 29 | -94.83140 | 0.18 | air |  |
| 30 | 98.32415 | 12.57 | 1.49845 / 81.0 | element 16 |
| 31 | -52.97465 | 2.19 | 1.80642 / 34.7 | element 17 |
| 32 | -229.41721 | 0.185 | air |  |
| 33 | 44.00661 | 10.67 | 1.49845 / 81.0 | element 18 |
| 34 | -781.33500 | 25.647 | air |  |
| 35 | 317.54697 | 2.27 | 1.72733 / 29.0 | element 19 |
| 36 | 41.18920 | 9.57 | air |  |
| 37 | 76.84985 | 4.9 | 1.85650 / 31.93 | element 20 |
| 38 | -270.68849 | 3.89 | air |  |
| 39 | -29.43401 | 1.8 | 1.82017 / 46.4 | element 21 |
| 40 | -38.87067 | d40 | air |  |
| 41 | 397.37249 | 2.25 | 1.48915 / 70.1 | element 22 |
| 42 | -757.85293 | d42 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 60.2 | mm | 0.241 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 82.4 | mm | 0.33 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 122 | mm | 0.501 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, none, 28, 29, 30, 31,
  32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42.
