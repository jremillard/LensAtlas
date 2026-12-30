# Lithography lens for 248 nm, NA 0.6, embodiment 2

- lens: US5956182A/table-3
- source: US5956182A
- example: Table 3, in text.md
- type: lithography, lenses
- elements: 30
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
"Projection optical system". 29 lenses of quartz and a filter.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248 nm, the wavelength of the lens.

## System

- Object at a distance of 92 from surface 1.
- Stop: surface 47.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2493.23732 | 25 | 1.50839 |  |
| 2 | -236.58134 | 10 | air |  |
| 3 | -148.11147 | 15 | 1.50839 |  |
| 4 | -148.34915 | 0.1 | air |  |
| 5 | 119.90171 | 35 | 1.50839 |  |
| 6 | 1824.15576 | 0.1 | air |  |
| 7 | 274.63898 | 15 | 1.50839 |  |
| 8 | 106.93904 | 13.726 | air |  |
| 9 | 671.60093 | 11 | 1.50839 |  |
| 10 | 110.28695 | 25 | air |  |
| 11 | -125.90464 | 11 | 1.50839 |  |
| 12 | 172.41263 | 64.79 | air |  |
| 13 | -1143.55993 | 23 | 1.50839 |  |
| 14 | -307.74033 | 0.1 | air |  |
| 15 | -8562.31817 | 30 | 1.50839 |  |
| 16 | -290.74206 | 0.1 | air |  |
| 17 | 1020.26237 | 45 | 1.50839 |  |
| 18 | -255.59916 | 0.1 | air |  |
| 19 | 171.99888 | 45 | 1.50839 |  |
| 20 | -14811.05009 | 0.1 | air |  |
| 21 | 193.20293 | 15 | 1.50839 |  |
| 22 | 118.39968 | 34.814 | air |  |
| 23 | -818.52074 | 15 | 1.50839 |  |
| 24 | 6209.5973 | 9.3 | air |  |
| 25 | -335.94897 | 11 | 1.50839 |  |
| 26 | 140.10037 | 40 | air |  |
| 27 | -153.76519 | 11 | 1.50839 |  |
| 28 | 1508.1673 | 9.572 | air |  |
| 29 | -482.58926 | 20 | 1.50839 |  |
| 30 | -251.12791 | 0.1 | air |  |
| 31 | -3776.08034 | 23 | 1.50839 |  |
| 32 | -458.90305 | 0.1 | air |  |
| 33 | 707.19806 | 40 | 1.50839 |  |
| 34 | -249.98389 | 0.1 | air |  |
| 35 | 196.24303 | 50 | 1.50839 |  |
| 36 | -761.51138 | 0.1 | air |  |
| 37 | 228.86296 | 15 | 1.50839 |  |
| 38 | 159.74733 | 0.1 | air |  |
| 39 | 145.33393 | 20 | 1.50839 |  |
| 40 | 141.86524 | 35 | air |  |
| 41 | -271.75071 | 11 | 1.50839 |  |
| 42 | 155.67524 | 20 | air |  |
| 43 | -744.49686 | 15 | 1.50839 |  |
| 44 | -729.49976 | 14.697 | air |  |
| 45 | -153.0535 | 11 | 1.50839 |  |
| 46 | -47484.19937 | 5 | air |  |
| 47 | infinity | 7 | air | stop |
| 48 | -897.96322 | 23.906 | 1.50839 |  |
| 49 | -210.31265 | 0.1 | air |  |
| 50 | 701.37353 | 35 | 1.50839 |  |
| 51 | -310.76514 | 0.1 | air |  |
| 52 | 262.98965 | 35 | 1.50839 |  |
| 53 | -1180.57855 | 0.1 | air |  |
| 54 | 181.3987 | 40 | 1.50839 |  |
| 55 | 1390.24765 | 0.1 | air |  |
| 56 | 154.33848 | 26.84 | 1.50839 |  |
| 57 | 456.12487 | 12.73 | air |  |
| 58 | -494.82949 | 44.682 | 1.50839 |  |
| 59 | -455.26201 | 0.1 | air |  |
| 60 | 692.73137 | 66.877 | 1.50839 |  |
| 61 | 1914.75411 | 20.467 | air |  |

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
- Field: 13.2 mm is the largest image height of the aberration plots.
- With NA 0.6 the path difference on the axis is 0.006 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
