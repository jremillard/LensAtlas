# Television zoom lens with anamorphic converter in front, 1.32 times

- lens: US7113344B2/example-2
- source: US7113344B2
- example: Numerical Example 2, in text.md
- type: zoom lens
- elements: 24
- surfaces: sphere, cylinder
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a television camera with four cylinder surfaces in front of it, which squeeze a wide
picture onto the sensor. By Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Cylinder: the radius cell gives the radius in the y-z plane and in the x-z plane.

## System

- Object at infinity.
- Stop: surface 22.
- Aperture: see the table.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | d11 | d19 | d22 | F-number |
|---|---|---|---|---|
| 1 | y: 128.3, x: infinity | 53.75 | 5.1 | 2.45 |
| 2 | y: -7592.18, x: infinity | 13.38 | 10.15 |  |
| 3 | y: -394.954, x: infinity | 6.32 | 1.15 | 3.77 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 128.3 | 30.87 | 1.74795 / 44.8 |  |
| 2 | -7592.181 | 21.07 | air |  |
| 3 | -394.954 | 6.81 | 1.83932 / 37.2 |  |
| 4 | y: 148.466, x: infinity | 7 | air |  |
| 5 | 600.261 | 2.2 | 1.76168 / 27.5 |  |
| 6 | 81.461 | 11.42 | 1.49845 / 81.6 |  |
| 7 | -290.956 | 7.63 | air |  |
| 8 | 86.701 | 7.86 | 1.62287 / 60.3 |  |
| 9 | 3044.71 | 0.15 | air |  |
| 10 | 66.016 | 6.01 | 1.73234 / 54.7 |  |
| 11 | 145.708 | d11 | air |  |
| 12 | 111.445 | 0.8 | 1.88814 / 40.8 |  |
| 13 | 16.812 | 4.65 | air |  |
| 14 | -47.842 | 0.7 | 1.82017 / 46.6 |  |
| 15 | 33.779 | 2.24 | air |  |
| 16 | 28.944 | 5.2 | 1.81264 / 25.4 |  |
| 17 | -29.192 | 0.54 | air |  |
| 18 | -24.664 | 0.7 | 1.79196 / 47.4 |  |
| 19 | 132.572 | d19 | air |  |
| 20 | -28.806 | 0.75 | 1.74679 / 49.3 |  |
| 21 | 37.218 | 3.81 | 1.85501 / 23.9 |  |
| 22 | 449.023 | d22 | air | aperture stop |
| 23 | infinity | 1.8 | air | aperture stop |
| 24 | infinity | 3.79 | 1.72793 / 38.0 |  |
| 25 | -46.584 | 0.2 | air |  |
| 26 | 166.701 | 3.92 | 1.51314 / 60.5 |  |
| 27 | -63.568 | 0.2 | air |  |
| 28 | 42.16 | 8.34 | 1.48915 / 70.2 |  |
| 29 | -33.917 | 1.66 | 1.83932 / 37.2 |  |
| 30 | 172.175 | 21.27 | air |  |
| 31 | 111.436 | 6.19 | 1.50349 / 56.4 |  |
| 32 | -44.823 | 0.2 | air |  |
| 33 | 82.661 | 1.4 | 1.83932 / 37.2 |  |
| 34 | 20.646 | 7.09 | 1.50349 / 56.4 |  |
| 35 | 284.915 | 0.2 | air |  |
| 36 | 60.636 | 7.53 | 1.51825 / 64.2 |  |
| 37 | -24.607 | 1.4 | 1.80811 / 46.6 |  |
| 38 | 105.806 | 0.3 | air |  |
| 39 | 44.171 | 6.68 | 1.50349 / 56.4 |  |
| 40 | -37.129 | 5 | air |  |
| 41 | infinity | 30 | 1.60718 / 38.0 |  |
| 42 | infinity | 16.2 | 1.51825 / 64.2 |  |
| 43 | infinity | 9.93192 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fy_1 | focal length in y | position 1 | 12.56 | mm | 0.0502 | printed | below the table |
| fy_2 | focal length in y | position 2 | 51.36 | mm | 0.205 | printed | below the table |
| fy_3 | focal length in y | position 3 | 244.88 | mm | 0.98 | printed | below the table |
| fx_1 | focal length in x | position 1 | 9.5 | mm | 0.038 | printed | below the table |
| fx_2 | focal length in x | position 2 | 38.85 | mm | 0.1554 | printed | below the table |
| fx_3 | focal length in x | position 3 | 185.25 | mm | 0.741 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text lost the minus signs of three radii: surface 2 (printed 7592.181), 20 (28.806) and 25
  here, 24 in the patent (46.584). The first follows from the printed power 0.0059 of the first
  cylinder lens. For the others all changes of up to six signs were tried, and only this one gives
  the printed focal lengths.
- The text prints 36.96 for the space after surface 11 in the middle position. It must be 35.96:
  then the three spaces have the same sum in all positions and the image stands still.
- The text runs the stop together with the surface before it (r22 = 449.023(aperture), d22 =
  variable, d22 = 1.80). Here the stop has its own row, surface 23, with 1.80 behind it, so the
  numbers behind it are one higher than in the patent.
- The printed full fields are 53.6 to 3.0 degrees in x and 24.2 to 1.3 degrees in y.
- F-numbers are those of the y direction; in x they are 1.85 to 2.85. Those of the middle position
  are not printed. The program tested the y direction; the focal lengths in x and the image place in
  both directions were tested too.
- The table was read by an AI from the text of the patent and traced before it was taken.
