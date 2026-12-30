# Lens for reading multiwell plates, telecentric on both sides, NA 0.55

- lens: US6198577B1/table-2
- source: US6198577B1
- example: Tables 1 and 2, in text.md
- type: inspection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.224
- numerical_aperture: 0.55
- object_field_mm: 127
- wavelength_um: 0.5876
- reading: AI

## Description

A big lens that takes one picture of a whole plate with hundreds of tiny test tubes, by Affymax and
Glaxo. All wells are seen straight from above, and the light reaches the cooled camera straight too.
It collects very much light. The distance between the first two lenses can be changed to fit the
wells to the pixels.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 25 from surface 1.
- Stop: surface 13.
- Numerical aperture at the object 0.1232.
- Field: object heights up to 63.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 762.2032 | 18.00098 | 1.5168 / 64.17 | BK7, field lens |
| 2 | -1583.1058 | 315.2902 | air |  |
| 3 | -2239.899 | 19.99996 | 1.5168 / 64.17 | BK7 |
| 4 | -469.4682 | 98.4758 | air |  |
| 5 | 736.3968 | 22.9997 | 1.65113 / 55.89 | LaKN22 |
| 6 | -499.9228 | 8.128 | air |  |
| 7 | 176.2252 | 25.00122 | 1.65113 / 55.89 | LaKN22 |
| 8 | 673.1 | 0.9906 | air |  |
| 9 | 67.1576 | 31.2293 | 1.77314 / 49.57 | LaFN28 |
| 10 | 76.8096 | 0 | air |  |
| 11 | 76.8096 | 8.20928 | 1.84666 / 23.8 | PBH53 |
| 12 | 39.7256 | 39.0652 | air |  |
| 13 | infinity | 18.669 | air | stop |
| 14 | -46.6344 | 5.66928 | 1.84666 / 23.8 | PBH53 |
| 15 | 360.9848 | 0 | air |  |
| 16 | 360.9848 | 38.28034 | 1.77314 / 49.57 | LaFN28 |
| 17 | -70.5104 | 2.4384 | air |  |
| 18 | 167.3606 | 33.10128 | 1.6968 / 55.5 | LAL14 |
| 19 | -210.4136 | 3.048 | air |  |
| 20 | 71.0692 | 27.0002 | 1.6968 / 55.5 | LAL14 |
| 21 | 265.811 | 2.0828 | air |  |
| 22 | 131.953 | 25.00122 | 1.5168 / 64.17 | BK7 |
| 23 | 196.9008 | 7.112 | air |  |
| 24 | -183.7944 | 5.00126 | 1.8061 / 40.9 | LAH53 |
| 25 | infinity | 12.68976 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.224 |  | 0.0009 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths except the object distance are printed in inches and multiplied by 25.4 here.
- Object distance: the text says about 25 mm from the object to the first lens.
- The second table marks each surface as hollow (CC) or not (CX). The signs were made from that.
- The indexes are printed with three decimals only. Here they are the catalog values of the printed
  glass names.
- Field: the text gives a diameter of about 5 inches (127 mm).
- US6271972B1 and US6476976B2 have the same tables.
- Real rays at NA 0.55 are sharpest about 0.14 mm in front of the focus of rays close to the axis,
  with a blur of 0.05 mm over the whole field.
- The table was read by an AI from the text of the patent and traced before it was taken.
