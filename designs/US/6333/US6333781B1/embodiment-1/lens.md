# Lithography lens for 248 nm, NA 0.65, 1/5, embodiment 1

- lens: US6333781B1/embodiment-1
- source: US6333781B1
- example: Table 1a, in text.md
- type: lithography, lenses
- elements: 29
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.65
- wavelength_um: 0.248
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 248 nm, by Nikon, from
the patent "Projection optical system and exposure apparatus and method".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248 nm, the wavelength of the lens.

## System

- Object at a distance of 95.789 from surface 1.
- Stop: surface 42.
- Numerical aperture at the object 0.13.
- Field: image heights up to 15.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 20 | 1.50839 |  |
| 2 | 336.17 | 15.668 | air |  |
| 3 | 563.367 | 34 | 1.50839 |  |
| 4 | -332.714 | 1 | air |  |
| 5 | 249.094 | 27.524 | 1.50839 |  |
| 6 | 1176.506 | 1 | air |  |
| 7 | 240.828 | 30.25 | 1.50839 |  |
| 8 | infinity | 1 | air |  |
| 9 | 244.881 | 31.413 | 1.50839 |  |
| 10 | 110.226 | 25.492 | air |  |
| 11 | 644.121 | 21.7 | 1.50839 |  |
| 12 | -328.953 | 1 | air |  |
| 13 | infinity | 13.65 | 1.50839 |  |
| 14 | 131.044 | 31.274 | air |  |
| 15 | -213.28 | 12.5 | 1.50839 |  |
| 16 | 218.736 | 26 | air |  |
| 17 | -136.472 | 14 | 1.50839 |  |
| 18 | infinity | 31.419 | air |  |
| 19 | infinity | 36.7 | 1.50839 |  |
| 20 | -173.675 | 12.082 | air |  |
| 21 | -132.991 | 31.308 | 1.50839 |  |
| 22 | -192.471 | 1 | air |  |
| 23 | -765.118 | 26.256 | 1.50839 |  |
| 24 | -285.268 | 1 | air |  |
| 25 | 2894.323 | 26.25 | 1.50839 |  |
| 26 | -526.328 | 1 | air |  |
| 27 | 507.49 | 27.709 | 1.50839 |  |
| 28 | -1947.222 | 1 | air |  |
| 29 | 240.851 | 33.368 | 1.50839 |  |
| 30 | 1110.453 | 1 | air |  |
| 31 | 192.088 | 35.174 | 1.50839 |  |
| 32 | 137.138 | 9.45 | air |  |
| 33 | 173.194 | 17.6 | 1.50839 |  |
| 34 | 129.182 | 38.413 | air |  |
| 35 | -281.451 | 13.5 | 1.50839 |  |
| 36 | 235.46 | 33.518 | air |  |
| 37 | -163.802 | 34 | 1.50839 |  |
| 38 | -1790.552 | 24.038 | air |  |
| 39 | infinity | 9.411 | air |  |
| 40 | -449.437 | 22.117 | 1.50839 |  |
| 41 | -234.289 | 3 | air |  |
| 42 | infinity | 10 | air | stop |
| 43 | 1108.176 | 29.2 | 1.50839 |  |
| 44 | -443.806 | 1 | air |  |
| 45 | 528.77 | 38 | 1.50839 |  |
| 46 | -505.654 | 18.01 | air |  |
| 47 | -257.696 | 24.75 | 1.50839 |  |
| 48 | -304.843 | 1 | air |  |
| 49 | 442.554 | 31.05 | 1.50839 |  |
| 50 | -3008.588 | 1 | air |  |
| 51 | 231.883 | 29.4 | 1.50839 |  |
| 52 | 520.812 | 1 | air |  |
| 53 | 173.241 | 29.75 | 1.50839 |  |
| 54 | 304.512 | 1 | air |  |
| 55 | 135.803 | 36 | 1.50839 |  |
| 56 | 367.207 | 4.609 | air |  |
| 57 | 555.265 | 20 | 1.50839 |  |
| 58 | 80.149 | 24.952 | air |  |
| 59 | 91.12 | 57.685 | 1.50839 |  |
| 60 | 621.786 | 18.023 | air |  |

The number in the material column is the index at 248 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.2 |  | 0.0008 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.65. The one at the object is
  calculated with the magnification.
- Misprint: the radius of surface 41 is printed as with two minus signs. One minus sign is used.
- Field: the image field has a diameter of 31.2 mm.
- With this correction the path difference on the axis at NA 0.65 is 0.079 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
