# Television zoom lens with built-in anamorphic lenses, 1.32 times

- lens: US7113344B2/example-1
- source: US7113344B2
- example: Numerical Example 1, in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere, cylinder
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a television camera. Four cylinder surfaces in the rear group squeeze a wide picture
onto the sensor. By Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Cylinder: the radius cell gives the radius in the y-z plane and in the x-z plane.

## System

- Object at infinity.
- Stop: surface 16.
- Aperture: see the table.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | d7 | d12 | d15 | F-number |
|---|---|---|---|---|
| 1 | 0.39 | 52.91 | 1.55 | 2.71 |
| 2 | 33.92 | 14.8 | 6.13 |  |
| 3 | 49.55 | 3.78 | 1.53 | 3.07 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1169.481 | 2.4 | 1.81265 / 25.4 |  |
| 2 | 98.429 | 10.83 | 1.51825 / 64.2 |  |
| 3 | -265.17 | 0.2 | air |  |
| 4 | 124.037 | 8.29 | 1.60548 / 60.7 |  |
| 5 | -281.395 | 0.2 | air |  |
| 6 | 51.797 | 6.46 | 1.64254 / 60.1 |  |
| 7 | 97.915 | d7 | air |  |
| 8 | 71.045 | 0.9 | 1.82017 / 46.6 |  |
| 9 | 17.601 | 6.01 | air |  |
| 10 | -21.542 | 0.9 | 1.77621 / 49.6 |  |
| 11 | 18.397 | 4.63 | 1.85501 / 23.9 |  |
| 12 | -4295.134 | d12 | air |  |
| 13 | -27.245 | 0.9 | 1.79013 / 44.2 |  |
| 14 | 31.613 | 3.84 | 1.85501 / 23.9 |  |
| 15 | 1125.345 | d15 | air |  |
| 16 | infinity | 1.6 | air | aperture stop |
| 17 | 10000 | 4.02 | 1.73234 / 54.7 |  |
| 18 | -32.342 | 0.2 | air |  |
| 19 | 107.938 | 3.6 | 1.48915 / 70.2 |  |
| 20 | -121.402 | 0.2 | air |  |
| 21 | 37.891 | 7.17 | 1.48915 / 70.2 |  |
| 22 | -36.452 | 1.2 | 1.83932 / 37.2 |  |
| 23 | 177.431 | 7 | air |  |
| 24 | y: 44.041, x: infinity | 4.62 | 1.60548 / 60.6 |  |
| 25 | y: -238.8, x: infinity | 11.67 | air |  |
| 26 | y: -868.64, x: infinity | 1.5 | 1.60718 / 38.0 |  |
| 27 | y: 29.333, x: infinity | 10.21 | air |  |
| 28 | 48.564 | 4.26 | 1.48915 / 70.2 |  |
| 29 | -193.706 | 0.2 | air |  |
| 30 | -210.911 | 1.2 | 1.83932 / 37.2 |  |
| 31 | 39.96 | 6.49 | 1.48915 / 70.2 |  |
| 32 | -33.683 | 0.2 | air |  |
| 33 | 43.464 | 6.21 | 1.53430 / 48.8 |  |
| 34 | -30.063 | 1.2 | 1.80811 / 46.6 |  |
| 35 | 113.246 | 0.2 | air |  |
| 36 | 56.783 | 2.98 | 1.55098 / 45.8 |  |
| 37 | -10000 | 3.8 | air |  |
| 38 | infinity | 30 | 1.60718 / 38.0 |  |
| 39 | infinity | 16.2 | 1.51825 / 64.2 |  |
| 40 | infinity | 6.014843 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fy_1 | focal length in y | position 1 | 13.6 | mm | 0.0544 | printed | below the table |
| fy_2 | focal length in y | position 2 | 52.1 | mm | 0.208 | printed | below the table |
| fy_3 | focal length in y | position 3 | 199.7 | mm | 0.799 | printed | below the table |
| fx_1 | focal length in x | position 1 | 10.3 | mm | 0.0412 | printed | below the table |
| fx_2 | focal length in x | position 2 | 39.5 | mm | 0.158 | printed | below the table |
| fx_3 | focal length in x | position 3 | 151.1 | mm | 0.6044 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text lost the minus signs of five radii: surfaces 3, 13, 20, 22 (printed 265.170, 27.245,
  121.402, 36.452) and 29, 32 (193.706, 33.683). The same zoom lens stands with its signs in
  US7095563B2, and with them all printed focal lengths come out.
- The patent prints one F-number, 2.05 to 2.32. It belongs to x; those of y in the table are 1.32
  times as large, the ratio of the focal lengths.
- F-numbers are those of the y direction; in x they are 2.05 to 2.32. Those of the middle position
  are not printed. The program tested the y direction; the focal lengths in x and the image place in
  both directions were tested too.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Corrected on 2026-12-30: the radius of surface 35 is 113.246; LensAtlas had 113.248 before, while
  the patent prints 113.246. Text of the patent.
