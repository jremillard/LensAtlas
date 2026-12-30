# Projection system with a curved mirror, 14 lenses, f/1.87

- lens: US11586104B2/example-1
- source: US11586104B2
- example: Example 1, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- f_number: 1.87
- numerical_aperture: 0.2672
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a screen very close to the projector, by Seiko Epson, from the patent
"Projection system and projector". 14 lenses make a real image of the display inside. A curved
mirror behind them enlarges it on the screen, about 100 to 170 times. 7 surfaces are aspheric. All
faces share one axis; only one half of the field is used. The table gives 3 screen distances.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 12.289 from surface 1.
- Stop: surface 17.
- Aperture: 17 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 3.9), (0, 7.8), (0, 11.594).
- Image: the screen, at the last thickness.

| position | d24 | d26 | d28 | d29 |
|---|---|---|---|---|
| 1 | 5.840914653 | 7.253760169 | 112.69379 | -300.6 |
| 2 | 0.732044248 | 12.14804445 | 112.9083761 | -245.8201358 |
| 3 | 11.5 | 2.045981489 | 112.2424833 | -399.6034469 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 30.093 | 1.51633 / 64.14 | plane plate |
| 2 | sphere | infinity | 0.1 | air |  |
| 3 | sphere | 34.08038 | 6.445108 | 1.593493 / 67 |  |
| 4 | sphere | -206.48587 | 0.2 | air |  |
| 5 | sphere | 25.54672 | 9.552012 | 1.592824 / 68.62 |  |
| 6 | sphere | -35.5408 | 1.184915 | 1.858833 / 30 |  |
| 7 | sphere | 28.7697 | 0.2 | air |  |
| 8 | sphere | 19.61022 | 6.030591 | 1.496997 / 81.61 |  |
| 9 | sphere | -1041.21309 | 1.015552 | 1.910822 / 35.25 |  |
| 10 | sphere | 26.6921 | 0.2 | air |  |
| 11 | even asphere | 21.23016 | 4.041041 | 1.58913 / 61.15 |  |
| 12 | even asphere | 208.11758 | 3.989475 | air |  |
| 13 | sphere | -40.08846 | 0.905805 | 1.658436 / 50.85 |  |
| 14 | sphere | 235.13984 | 1.057334 | air |  |
| 15 | sphere | 52.98034 | 5.381552 | 1.69895 / 30.05 |  |
| 16 | sphere | -25.93243 | 7.024006 | air |  |
| 17 | sphere | infinity | 6.895388 | air | stop |
| 18 | sphere | 99.2473 | 0.946601 | 1.870705 / 40.73 |  |
| 19 | sphere | 24.67898 | 19.4246 | air |  |
| 20 | sphere | 74.4767 | 5.708155 | 1.75211 / 25.05 |  |
| 21 | sphere | -295.96509 | 47.995 | air |  |
| 22 | sphere | 49.89052 | 23.831858 | 1.437001 / 95.1 |  |
| 23 | sphere | -87.89124 | 2.739165 | 1.953747 / 32.32 |  |
| 24 | sphere | 100.68717 | d24 | air |  |
| 25 | even asphere | 104.82638 | 9.968793 | 1.531131 / 55.75 |  |
| 26 | even asphere | 81.25321 | d26 | air |  |
| 27 | even asphere | -202.16766 | 6.992552 | 1.531131 / 55.75 |  |
| 28 | even asphere | 56.59199 | d28 | air |  |
| 29 | even asphere | -49.23267 | d29 | mirror |  |
| 30 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 11 | -0.05033838 | -2.077345E-05 | 8.180631E-08 | 1.244181E-09 | 0 | 0 | 0 |
| 12 | 26.329 | 4.454811E-05 | 1.667027E-07 | 1.153712E-09 | 3.700696E-12 | 0 | 0 |
| 25 | 4.405623 | -1.183644E-06 | 2.75079E-09 | -2.078892E-12 | 3.434257E-16 | 0 | 0 |
| 26 | -23.37328 | -7.181038E-06 | 1.116968E-08 | -6.253089E-12 | 1.205875E-15 | 0 | 0 |
| 27 | -51.2792 | 5.458571E-06 | -9.843486E-11 | -6.289547E-13 | 1.913166E-16 | 0 | 0 |
| 28 | 0.4714359 | 4.155519E-07 | -3.720156E-09 | 2.228776E-12 | -5.323326E-16 | 0 | 0 |
| 29 | -0.8308679 | 5.437761E-07 | -1.332766E-10 | 2.800604E-14 | -4.572199E-18 | 3.980803E-22 | -1.920941E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_height | height on the screen | ray from the edge of the display, position 3 | 1970.754 | mm | 10 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists this lens from the screen to the display. It is turned round here, from the
  display to the screen, like the other systems of this maker.
- A flat mirror folds the light. It is left out here: the path is drawn straight, with the same
  distances, and all signs behind it are turned.
- The Y column of the table gives 11.594 mm at the display; this is used as the edge of the display.
- The focal length is not printed. The table gives -2.171 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
