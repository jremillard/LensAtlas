# Lithography lens for 248 nm, NA 0.6, example 5

- lens: US5808814A/example-5
- source: US5808814A
- example: Example 5, in text.md
- type: lithography, lenses
- elements: 24
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.248
- reading: AI

## Description

A reduction lens for wafer steppers with ultraviolet light of 248 nm, by Nikon, from the patent
"Short wavelength projection optical system". All lenses are of quartz.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248 nm, the wavelength of the lens.

## System

- Object at a distance of 109.084 from surface 1.
- Stop: surface 31.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1429.4466 | 23.206 | 1.50839 |  |
| 2 | -237.8825 | 2.679 | air |  |
| 3 | 284.949 | 18.564 | 1.50839 |  |
| 4 | 2543.1908 | 0.901 | air |  |
| 5 | 182.9345 | 22.354 | 1.50839 |  |
| 6 | 1843.7771 | 0.5 | air |  |
| 7 | 156.9109 | 13.2 | 1.50839 |  |
| 8 | 92.2005 | 10.95 | air |  |
| 9 | 195.368 | 13.2 | 1.50839 |  |
| 10 | 99.6277 | 20.263 | air |  |
| 11 | -205.8066 | 13.2 | 1.50839 |  |
| 12 | 170.3134 | 22.789 | air |  |
| 13 | -2041.9105 | 13.2 | 1.50839 |  |
| 14 | 250.8359 | 39.135 | air |  |
| 15 | -101.0171 | 38.918 | 1.50839 |  |
| 16 | -138.9455 | 0.5 | air |  |
| 17 | -371.9355 | 21.216 | 1.50839 |  |
| 18 | -208.5422 | 0.5 | air |  |
| 19 | 456.009 | 37.838 | 1.50839 |  |
| 20 | -334.2789 | 0.5 | air |  |
| 21 | 260.2819 | 40.62 | 1.50839 |  |
| 22 | -571.1082 | 0.5 | air |  |
| 23 | 253.6973 | 22.836 | 1.50839 |  |
| 24 | 738.8543 | 0.5 | air |  |
| 25 | 151.1963 | 30.931 | 1.50839 |  |
| 26 | 103.4086 | 33.478 | air |  |
| 27 | -216.0894 | 13.2 | 1.50839 |  |
| 28 | 129.6536 | 29.657 | air |  |
| 29 | -140.3622 | 15.849 | 1.50839 |  |
| 30 | 1464.5072 | 31.048 | air |  |
| 31 | infinity | 19.657 | air | stop |
| 32 | -717.8963 | 25.457 | 1.50839 |  |
| 33 | -195.6305 | 0.5 | air |  |
| 34 | 481.0396 | 28.1 | 1.50839 |  |
| 35 | -570.0658 | 0.5 | air |  |
| 36 | 277.7841 | 35.703 | 1.50839 |  |
| 37 | -762.9426 | 17.046 | air |  |
| 38 | -229.4275 | 13.2 | 1.50839 |  |
| 39 | -390.7874 | 0.5 | air |  |
| 40 | 300.162 | 38.93 | 1.50839 |  |
| 41 | -450.251 | 0.5 | air |  |
| 42 | 129.3465 | 37.088 | 1.50839 |  |
| 43 | 623.5795 | 0.5 | air |  |
| 44 | 115.7912 | 20.137 | 1.50839 |  |
| 45 | 153.2106 | 14.003 | air |  |
| 46 | -1346.7279 | 35.923 | 1.50839 |  |
| 47 | 49.8199 | 11.44 | air |  |
| 48 | 49.6263 | 23.992 | 1.50839 |  |
| 49 | 591.8956 | 15.508 | air |  |

The number in the material column is the index at 248 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.6. The one at the object is
  calculated with the magnification.
- The stop has a row of its own here, so the numbers behind it are one higher than in the patent.
- Field: 26.4 mm is the diameter on the wafer, printed for example 1. The height is half of it.
- With NA 0.6 the path difference on the axis is 0.15 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
