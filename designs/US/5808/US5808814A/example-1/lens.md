# Lithography lens for 248 nm, NA 0.6, example 1

- lens: US5808814A/example-1
- source: US5808814A
- example: Example 1, in text.md
- type: lithography, lenses
- elements: 19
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

- Object at a distance of 100 from surface 1.
- Stop: surface 23.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 21.972 | 1.50839 |  |
| 2 | -219.5343 | 0.5 | air |  |
| 3 | 418.1439 | 22.903 | 1.50839 |  |
| 4 | -372.1487 | 55.092 | air |  |
| 5 | 228.2689 | 13.2 | 1.50839 |  |
| 6 | 92.9574 | 20.901 | air |  |
| 7 | -242.8683 | 13.2 | 1.50839 |  |
| 8 | 152.7388 | 35.238 | air |  |
| 9 | -83.6596 | 54.246 | 1.50839 |  |
| 10 | -137.0918 | 0.5 | air |  |
| 11 | -527.7039 | 22.786 | 1.50839 |  |
| 12 | -211.5084 | 0.5 | air |  |
| 13 | 305.1996 | 39.999 | 1.50839 |  |
| 14 | -309.0586 | 0.5 | air |  |
| 15 | 326.3851 | 27.483 | 1.50839 |  |
| 16 | -1029.3143 | 0.5 | air |  |
| 17 | 101.2218 | 20.693 | 1.50839 |  |
| 18 | 90.6354 | 39.144 | air |  |
| 19 | -267.5363 | 13.2 | 1.50839 |  |
| 20 | 131.3186 | 35.422 | air |  |
| 21 | -113.1086 | 22.457 | 1.50839 |  |
| 22 | -743.8803 | 65.268 | air |  |
| 23 | infinity | 18.503 | air | stop |
| 24 | -377.6071 | 23.981 | 1.50839 |  |
| 25 | -215.142 | 0.5 | air |  |
| 26 | -2352.6425 | 27.858 | 1.50839 |  |
| 27 | -316.8095 | 0.5 | air |  |
| 28 | 500.0254 | 36.719 | 1.50839 |  |
| 29 | -566.9346 | 0.5 | air |  |
| 30 | 201.8472 | 42.566 | 1.50839 |  |
| 31 | 1337.8302 | 0.5 | air |  |
| 32 | 196.1627 | 32.164 | 1.50839 |  |
| 33 | 598.1194 | 0.5 | air |  |
| 34 | 139.3671 | 50.074 | 1.50839 |  |
| 35 | 213.1926 | 11.44 | air |  |
| 36 | 9000 | 54.04 | 1.50839 |  |
| 37 | 49.5517 | 18.833 | air |  |
| 38 | 48.0703 | 20.415 | 1.50839 |  |
| 39 | 1571.0501 | 15.203 | air |  |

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
- Misprints: the patent prints 50.040 for the thickness of surface 35, 1029.3143 for the radius of
  surface 16 and 2352.6425 for the radius of surface 25. With 54.040 the total length is 980 mm as
  in the other examples, and with the other signs of both radii the printed magnification and image
  distance follow. These are used.
- The stop has a row of its own here, so the numbers behind it are one higher than in the patent.
- Field: 26.4 mm is the diameter on the wafer, printed for example 1. The height is half of it.
- With this correction the path difference on the axis at NA 0.6 is 0.085 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
