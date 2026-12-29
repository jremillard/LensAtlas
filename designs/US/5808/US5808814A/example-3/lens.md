# Lithography lens for 248 nm, NA 0.6, example 3

- lens: US5808814A/example-3
- source: US5808814A
- example: Example 3, in text.md
- type: lithography, lenses
- elements: 22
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

- Object at a distance of 100.022 from surface 1.
- Stop: surface 27.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1035.4918 | 23.355 | 1.50839 |  |
| 2 | -243.8838 | 0.882 | air |  |
| 3 | 202.542 | 26.395 | 1.50839 |  |
| 4 | -583.4769 | 18.415 | air |  |
| 5 | 189.226 | 13.827 | 1.50839 |  |
| 6 | 109.2412 | 14.229 | air |  |
| 7 | 260.5493 | 13.2 | 1.50839 |  |
| 8 | 112.2878 | 21.138 | air |  |
| 9 | -129.3924 | 13.2 | 1.50839 |  |
| 10 | 162.7234 | 70.326 | air |  |
| 11 | -93.7255 | 35.314 | 1.50839 |  |
| 12 | -130.6305 | 0.5 | air |  |
| 13 | -434.5127 | 24.568 | 1.50839 |  |
| 14 | -189.6052 | 0.5 | air |  |
| 15 | 3472.0293 | 29.708 | 1.50839 |  |
| 16 | -332.9038 | 0.5 | air |  |
| 17 | 279.0422 | 44.078 | 1.50839 |  |
| 18 | -424.556 | 0.5 | air |  |
| 19 | 233.3057 | 24.361 | 1.50839 |  |
| 20 | 693.7685 | 0.5 | air |  |
| 21 | 147.2276 | 29.622 | 1.50839 |  |
| 22 | 102.9836 | 35.341 | air |  |
| 23 | -223.2687 | 13.2 | 1.50839 |  |
| 24 | 133.9612 | 31.903 | air |  |
| 25 | -126.4786 | 14.396 | 1.50839 |  |
| 26 | -9000 | 36.951 | air |  |
| 27 | infinity | 14.768 | air | stop |
| 28 | -490.9308 | 24.929 | 1.50839 |  |
| 29 | -190.8527 | 0.5 | air |  |
| 30 | 698.5103 | 28.798 | 1.50839 |  |
| 31 | -406.1288 | 0.5 | air |  |
| 32 | 261.7071 | 38.226 | 1.50839 |  |
| 33 | -823.4878 | 18.27 | air |  |
| 34 | -233.8363 | 13.2 | 1.50839 |  |
| 35 | -408.9672 | 0.5 | air |  |
| 36 | 353.5677 | 38.745 | 1.50839 |  |
| 37 | -415.4598 | 0.5 | air |  |
| 38 | 138.1435 | 37.331 | 1.50839 |  |
| 39 | 794.2109 | 0.5 | air |  |
| 40 | 121.6915 | 23.093 | 1.50839 |  |
| 41 | 169.5366 | 13.835 | air |  |
| 42 | -980.2205 | 41.588 | 1.50839 |  |
| 43 | 49.9566 | 12.423 | air |  |
| 44 | 49.4098 | 19.963 | 1.50839 |  |
| 45 | 763.1561 | 15.401 | air |  |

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
- With NA 0.6 the path difference on the axis is 0.16 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
