# Zoom lens, 21 elements, 45.07 to 91 mm

- lens: US8149519B2/example-1
- source: US8149519B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 45.07 to 91
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panavision International, L.P. from the patent "High-speed zoom lens". It has 21
elements. The focal length is 45.07 to 91 mm. The table gives 3 positions.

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
| 1 | 45.07 | 1.55 | 35.84483 | 39.88684 |
| 2 | 61.4 | 10.38741 | 20.91735 | 45.94803 |
| 3 | 91 | 18.80265 | 2.17103 | 56.27258 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 224.56391 | 2.67 | 1.48915 / 70.1 | element 1 |
| 2 | 75.94191 | 14.07 | air |  |
| 3 | -125.16421 | 3.7 | 1.85504 / 23.64 | element 2 |
| 4 | -71.46367 | 0.125 | air |  |
| 5 | 152.86189 | 1.52 | 1.85649 / 32.03 | element 3 |
| 6 | 32.40406 | 6.55 | 1.85504 / 23.64 | element 4 |
| 7 | 85.97383 | 6.87 | air |  |
| 8 | -46.62708 | 1.73 | 1.80642 / 34.7 | element 5 |
| 9 | -244.48570 | 2.2 | 1.81266 / 25.16 | element 6 |
| 10 | -165.82221 | 1.4 | air |  |
| 11 | 197.72645 | 5.6 | 1.80811 / 46.3 | element 7 |
| 12 | -150.72018 | 0.14 | air |  |
| 13 | 489.96934 | 1.56 | 1.81266 / 25.16 | element 8 |
| 14 | 48.00195 | 10.3 | 1.69401 / 54.6 | element 9 |
| 15 | -95.70508 | 0.14 | air |  |
| 16 | 74.09217 | 4.6 | 1.62033 / 63.0 | element 10 |
| 17 | 493.47640 | d17 | air |  |
| 18 | infinity | 0.95 | air |  |
| 19 | -173.57707 | 1.59 | 1.70557 / 41.0 | element 11 |
| 20 | 54.15513 | 6.787 | air |  |
| 21 | -40.34047 | 1.51 | 1.60520 / 65.1 | element 12 |
| 22 | 79.44781 | 6.5 | 1.85500 / 23.69 | element 13 |
| 23 | -121.32492 | 1.23 | air |  |
| 24 | -277.97065 | 1.75 | 1.81266 / 25.16 | element 14 |
| 25 | -1830.78335 | d25 | air |  |
| 26 | infinity | 1 | air | stop |
| 27 | 621.53546 | 5 | 1.49845 / 81.0 | element 15 |
| 28 | -71.11105 | 0.18 | air |  |
| 29 | 101.68810 | 9.87 | 1.49845 / 81.0 | element 16 |
| 30 | -50.21879 | 1.65 | 1.80642 / 34.7 | element 17 |
| 31 | -226.98033 | 0.195 | air |  |
| 32 | 44.12738 | 7.27 | 1.49845 / 81.0 | element 18 |
| 33 | 284.21799 | 25.647 | air |  |
| 34 | 89.43694 | 1.71 | 1.72310 / 29.3 | element 19 |
| 35 | 38.94768 | 9.57 | air |  |
| 36 | 74.54695 | 3.77 | 1.88815 / 40.5 | element 20 |
| 37 | -71.28775 | 3.92 | air |  |
| 38 | -42.02146 | 1.7 | 1.82017 / 46.4 | element 21 |
| 39 | -202.89230 | d39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 45.07 | mm | 0.18 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 61.4 | mm | 0.246 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 91 | mm | 0.501 | printed | TABLE-US-00001 or the text next to it |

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
