# Lithography lens for 248 nm, NA 0.75, embodiment 1

- lens: US6538821B2/embodiment-1
- source: US6538821B2
- example: Table 1, in text.md
- type: lithography, lenses
- elements: 28
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.75
- wavelength_um: 0.2484
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 248 nm, by Nikon, from
the patent "Projection optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 53.511517 from surface 1.
- Stop: surface 43.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 13.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 424.57965 | 14 | 1.50839 |  |
| 2 | 276.57711 | 3.070692 | air |  |
| 3 | 376.88702 | 22.426998 | 1.50839 |  |
| 4 | -388.71851 | 0.50111 | air |  |
| 5 | 295.50751 | 27.657694 | 1.50839 |  |
| 6 | -254.24538 | 0.5 | air |  |
| 7 | 358.54914 | 14 | 1.50839 |  |
| 8 | 195.82711 | 12.647245 | air | asphere |
| 9 | -639.41262 | 13 | 1.50839 |  |
| 10 | 150.39696 | 24.664558 | air |  |
| 11 | -144.69206 | 13.5 | 1.50839 |  |
| 12 | 322.10513 | 28.955373 | air |  |
| 13 | -109.83313 | 16 | 1.50839 |  |
| 14 | -207.929 | 15.959652 | air |  |
| 15 | -160.80348 | 26 | 1.50839 |  |
| 16 | -141.44401 | 5.067636 | air |  |
| 17 | -1685.98156 | 41.213135 | 1.50839 |  |
| 18 | -211.20833 | 0.774762 | air |  |
| 19 | 2440.61849 | 33 | 1.50839 |  |
| 20 | -448.06815 | 0.5 | air |  |
| 21 | 564.27683 | 33 | 1.50839 |  |
| 22 | 5923.72721 | 0.5 | air |  |
| 23 | 243.35532 | 44.114198 | 1.50839 |  |
| 24 | -21708.35359 | 3 | air |  |
| 25 | 153.14351 | 40.732633 | 1.50839 |  |
| 26 | 319.8599 | 3 | air |  |
| 27 | 339.65899 | 19 | 1.50839 |  |
| 28 | 157.46424 | 18.907281 | air |  |
| 29 | 743.92557 | 16 | 1.50839 |  |
| 30 | 112.50731 | 38.722843 | air |  |
| 31 | -161.32909 | 14 | 1.50839 |  |
| 32 | 281.95994 | 26.642118 | air | asphere |
| 33 | -160.27838 | 17 | 1.50839 |  |
| 34 | 449.56755 | 10.306295 | air |  |
| 35 | 1951.49846 | 19 | 1.50839 |  |
| 36 | 877.78564 | 6.606143 | air |  |
| 37 | -9151.8755 | 29.645235 | 1.50839 |  |
| 38 | -299.45605 | 0.532018 | air |  |
| 39 | 3339.76762 | 35.747859 | 1.50839 |  |
| 40 | -299.74075 | 0.646375 | air |  |
| 41 | 822.44376 | 33 | 1.50839 |  |
| 42 | -550.76603 | 2.970732 | air |  |
| 43 | infinity | 16.774949 | air | stop |
| 44 | 562.40254 | 31.717853 | 1.50839 |  |
| 45 | -1626.95189 | 71.859285 | air |  |
| 46 | 481.08843 | 33.425832 | 1.50839 |  |
| 47 | -1672.85856 | 0.5 | air |  |
| 48 | 188.39765 | 49.237219 | 1.50839 |  |
| 49 | 3293.78061 | 0.5 | air |  |
| 50 | 158.00533 | 35.070956 | 1.50839 |  |
| 51 | 502.57007 | 11.179008 | air |  |
| 52 | -1621.68742 | 18 | 1.50839 |  |
| 53 | 226.39742 | 2.757724 | air |  |
| 54 | 122.08486 | 43.603688 | 1.50839 |  |
| 55 | 278.54937 | 2.018765 | air |  |
| 56 | 350.99846 | 39.566779 | 1.50839 |  |
| 57 | 5458.39044 | 12.000001 | air |  |

The number in the material column is the index at 248.4 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -5.28194E-08 | -1.94253E-12 | -3.35061E-17 | 1.30681E-21 |
| 32 | 0 | 2.83261E-08 | -2.83101E-12 | -3.34419E-17 | 4.69334E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.75. The one at the object is
  calculated with the magnification.
- Field: object heights up to 52.8 are printed, 13.2 at the image.
- With NA 0.75 the path difference on the axis is 0.00091 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
