# Lithography lens for 248 nm, NA 0.6, example 2

- lens: US5808814A/example-2
- source: US5808814A
- example: Example 2, in text.md
- type: lithography, lenses
- elements: 20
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

- Object at a distance of 100.005 from surface 1.
- Stop: surface 25.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2885.7578 | 22.338 | 1.50839 |  |
| 2 | -225.8625 | 0.5 | air |  |
| 3 | 292.3214 | 23.235 | 1.50839 |  |
| 4 | -570.9909 | 32.507 | air |  |
| 5 | 171.9983 | 13.2 | 1.50839 |  |
| 6 | 102.7355 | 15.52 | air |  |
| 7 | 247.7947 | 13.2 | 1.50839 |  |
| 8 | 112.8554 | 17.339 | air |  |
| 9 | -285.1155 | 19.524 | 1.50839 |  |
| 10 | 184.7278 | 30.188 | air |  |
| 11 | -82.8626 | 55.022 | 1.50839 |  |
| 12 | -133.2816 | 0.5 | air |  |
| 13 | -558.7588 | 23.285 | 1.50839 |  |
| 14 | -211.8646 | 0.5 | air |  |
| 15 | 287.9933 | 38.933 | 1.50839 |  |
| 16 | -360.6154 | 0.5 | air |  |
| 17 | 291.9108 | 29.232 | 1.50839 |  |
| 18 | -1047.2563 | 0.5 | air |  |
| 19 | 101.2961 | 20.417 | 1.50839 |  |
| 20 | 90.4508 | 38.782 | air |  |
| 21 | -272.8878 | 13.2 | 1.50839 |  |
| 22 | 129.001 | 34.605 | air |  |
| 23 | -115.4078 | 22.894 | 1.50839 |  |
| 24 | -1276.196 | 65.482 | air |  |
| 25 | infinity | 17.768 | air | stop |
| 26 | -390.0579 | 23.653 | 1.50839 |  |
| 27 | -217.6774 | 0.5 | air |  |
| 28 | 5786.7268 | 30.606 | 1.50839 |  |
| 29 | -324.3366 | 0.5 | air |  |
| 30 | 528.213 | 34.304 | 1.50839 |  |
| 31 | -596.4222 | 0.5 | air |  |
| 32 | 195.3567 | 42.014 | 1.50839 |  |
| 33 | 1173.4808 | 0.5 | air |  |
| 34 | 195.05 | 30.775 | 1.50839 |  |
| 35 | 544.8555 | 0.5 | air |  |
| 36 | 136.8421 | 47.721 | 1.50839 |  |
| 37 | 209.9488 | 11.371 | air |  |
| 38 | 4581.9271 | 51.322 | 1.50839 |  |
| 39 | 50.2785 | 19.402 | air |  |
| 40 | 48.9832 | 22.014 | 1.50839 |  |
| 41 | 2090.6182 | 15.146 | air |  |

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
- With NA 0.6 the path difference on the axis is 0.09 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
