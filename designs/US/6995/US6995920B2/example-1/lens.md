# Television zoom lens with anamorphic converter behind it, 1.32 times

- lens: US6995920B2/example-1
- source: US6995920B2
- example: Numerical Example 1, in text.md
- type: zoom lens
- elements: 29
- surfaces: sphere, cylinder
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a television camera with a converter between the lens and the camera. Cylinder
lenses in it squeeze a wide picture onto the sensor. By Canon.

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
| 1 | 0.39 | 52.91 | 1.55 | 2.56 |
| 2 | 33.92 | 14.8 | 6.13 |  |
| 3 | 49.55 | 3.78 | 1.53 | 2.9 |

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
| 23 | 177.431 | 30 | air |  |
| 24 | 48.564 | 4.26 | 1.48915 / 70.2 |  |
| 25 | -193.706 | 0.2 | air |  |
| 26 | -210.911 | 1.2 | 1.83932 / 37.2 |  |
| 27 | 39.96 | 6.49 | 1.48915 / 70.2 |  |
| 28 | -33.683 | 0.2 | air |  |
| 29 | 43.464 | 6.21 | 1.53430 / 48.8 |  |
| 30 | -30.063 | 1.2 | 1.80811 / 46.6 |  |
| 31 | 113.246 | 0.2 | air |  |
| 32 | 56.783 | 2.98 | 1.55098 / 45.8 |  |
| 33 | -10000 | 2.4 | air |  |
| 34 | -7839.44 | 1.5 | 1.88815 / 40.8 |  |
| 35 | 23.812 | 11.72 | air |  |
| 36 | -53.891 | 1.5 | 1.88815 / 40.8 |  |
| 37 | -398.617 | 0.2 | air |  |
| 38 | 70.482 | 6.77 | 1.81264 / 25.4 |  |
| 39 | -44.05 | 0.31 | air |  |
| 40 | y: infinity, x: -53.902 | 1.5 | 1.51825 / 64.1 |  |
| 41 | y: infinity, x: 63.16 | 13.52 | air |  |
| 42 | y: infinity, x: 128.438 | 4.68 | 1.88815 / 40.8 |  |
| 43 | y: infinity, x: -80.144 | 0.2 | air |  |
| 44 | 42.096 | 8.88 | 1.48915 / 70.2 |  |
| 45 | -35.579 | 1.5 | 1.81264 / 25.4 |  |
| 46 | 357.584 | 0.2 | air |  |
| 47 | 199.741 | 5.28 | 1.48915 / 70.2 |  |
| 48 | -46.226 | 2 | air |  |
| 49 | infinity | 30 | 1.60718 / 38.0 |  |
| 50 | infinity | 16.2 | 1.51825 / 64.2 |  |
| 51 | infinity | 5.888538 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fy_1 | focal length in y | position 1 | 12.88 | mm | 0.0515 | printed | below the table |
| fy_2 | focal length in y | position 2 | 49.33 | mm | 0.197 | printed | below the table |
| fy_3 | focal length in y | position 3 | 188.96 | mm | 0.756 | printed | below the table |
| fx_1 | focal length in x | position 1 | 9.74 | mm | 0.039 | printed | below the table |
| fx_2 | focal length in x | position 2 | 37.31 | mm | 0.1492 | printed | below the table |
| fx_3 | focal length in x | position 3 | 142.93 | mm | 0.5717 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The same zoom lens for television is printed in US7095563B2.
- The text lost the minus signs of three radii: surface 3 (printed 265.170, see US7095563B2), 43
  (80.144; table 4 of this patent has -80.144) and 48 (46.226). With them all printed focal lengths
  come out.
- The printed full field is 56.2 to 4.2 degrees.
- F-numbers are those of the y direction; in x they are 1.94 to 2.19. Those of the middle position
  are not printed. The program tested the y direction; the focal lengths in x and the image place in
  both directions were tested too.
- The table was read by an AI from the text of the patent and traced before it was taken.
