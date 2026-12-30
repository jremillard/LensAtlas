# Lithography lens for 365 nm, NA 0.6, embodiment 1

- lens: US5781278A/table-1-1
- source: US5781278A
- example: Table 1-1, in text.md
- type: lithography, lenses
- elements: 29
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.365
- reading: AI

## Description

A reduction lens for wafer steppers with the light of the i-line of a mercury lamp (365 nm), by
Nikon, from the patent "Projection optical system and exposure apparatus with the same". Six groups
of lenses, telecentric on both sides.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 365 nm, the wavelength of the lens.

## System

- Object at a distance of 83.64 from surface 1.
- Stop: not given in the text. Use surface 36. No expected value depends on it.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.35.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12677.136 | 8.182 | 1.61298 |  |
| 2 | 293.4978 | 19.777 | air |  |
| 3 | 733.0945 | 19.908 | 1.61536 |  |
| 4 | -276.2965 | 0.902 | air |  |
| 5 | 160.5226 | 27.774 | 1.61536 |  |
| 6 | -1121.887 | 0.903 | air |  |
| 7 | 197.0142 | 19.561 | 1.61536 |  |
| 8 | -5123.833 | 3.68 | air |  |
| 9 | -808.8663 | 8.321 | 1.61298 |  |
| 10 | 97.3205 | 17.113 | air |  |
| 11 | 508.6693 | 17.637 | 1.48734 |  |
| 12 | -209.314 | 0.728 | air |  |
| 13 | 1018.142 | 26.122 | 1.61536 |  |
| 14 | 104.9497 | 21.817 | air |  |
| 15 | -133.4481 | 8.182 | 1.61536 |  |
| 16 | 294.1678 | 23.755 | air |  |
| 17 | -83.4305 | 16.32 | 1.61536 |  |
| 18 | infinity | 1.504 | air |  |
| 19 | -17955.912 | 33.996 | 1.48734 |  |
| 20 | -144.4431 | 0.454 | air |  |
| 21 | -282.6077 | 22.793 | 1.61536 |  |
| 22 | -150.7697 | 0.448 | air |  |
| 23 | 12827.403 | 22.385 | 1.61536 |  |
| 24 | -312.1358 | 0.436 | air |  |
| 25 | 254.9928 | 31.655 | 1.61536 |  |
| 26 | -1227.045 | 31.029 | air |  |
| 27 | 292.1926 | 35.591 | 1.61536 |  |
| 28 | 12400.116 | 1.598 | air |  |
| 29 | 155.6453 | 41.806 | 1.61298 |  |
| 30 | 102.2932 | 24.043 | air |  |
| 31 | -292.688 | 8.182 | 1.61298 |  |
| 32 | 175.8594 | 23.488 | air |  |
| 33 | -109.0332 | 20.202 | 1.61298 |  |
| 34 | 298.658 | 0.896 | air |  |
| 35 | 288.8583 | 26.185 | 1.48734 |  |
| 36 | -14594.326 | 20.767 | air |  |
| 37 | -1255.597 | 24.418 | 1.48734 |  |
| 38 | -160.4655 | 0.445 | air |  |
| 39 | 371.749 | 26.93 | 1.48734 |  |
| 40 | -316.7563 | 0.447 | air |  |
| 41 | 589.2451 | 22.727 | 1.61536 |  |
| 42 | -1496.002 | 19.748 | air |  |
| 43 | -181.9479 | 19.374 | 1.61298 |  |
| 44 | -235.3947 | 0.444 | air |  |
| 45 | 573.561 | 22.727 | 1.61536 |  |
| 46 | 1738.076 | 0.446 | air |  |
| 47 | 150.2531 | 32.718 | 1.48734 |  |
| 48 | 4993.174 | 0.437 | air |  |
| 49 | 112.2373 | 27.348 | 1.48734 |  |
| 50 | 367.9341 | 5.301 | air |  |
| 51 | 835.315 | 8.182 | 1.61298 |  |
| 52 | 84.4017 | 4.924 | air |  |
| 53 | 95.5273 | 19.397 | 1.48734 |  |
| 54 | 254.9529 | 0.879 | air |  |
| 55 | 146.2194 | 46.552 | 1.61298 |  |
| 56 | 99.6039 | 0.885 | air |  |
| 57 | 67.5095 | 29.77 | 1.48734 |  |
| 58 | 301.6801 | 14.121 | air |  |

The number in the material column is the index at 365 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that the image side is telecentric. With the stop
  at surface 36 the middle rays reach the image nearly straight, so that is the best guess.
- Aperture: the patent gives the numerical aperture at the image, 0.6. The one at the object is
  calculated with the magnification.
- Misprint: the patent prints 128677.136 for the radius of surface 1. The magnification is then
  0.2491 and the image lies 0.02 mm too far. With 12677.136 both agree with the print and the light
  on the axis meets much better in one point. 12677.136 is used.
- Field: 26.7 mm is the diameter on the wafer. The height is half of it.
- With this correction the path difference on the axis at NA 0.6 is 0.011 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
