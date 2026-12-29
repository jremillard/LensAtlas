# Lithography lens with a concave mirror, 193 nm, NA 0.6, embodiment 1

- lens: US6157498A/table-1
- source: US6157498A
- example: Tables 1 and 2, in text.md
- type: lithography, mirrors and lenses
- elements: 27
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.1934
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 193 nm, by Nikon, from the patent
"Dual-imaging optical system". A first part with a concave mirror, passed twice, makes a picture in
between. The second part, of lenses only, focuses it on the wafer. Lenses of quartz and calcium
fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 193.4 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 160 from surface 1.
- Stop: surface 37.
- Numerical aperture at the object 0.15.
- Field: object heights up to 72.
- Image: surface 56, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 98.99633 | air |  |
| 2 | sphere | 1140.2648 | 40 | 1.50138 |  |
| 3 | sphere | -579.11541 | 255.01123 | air |  |
| 4 | sphere | 1182.8555 | 15 | 1.56019 |  |
| 5 | sphere | 409.99148 | 124.15981 | air |  |
| 6 | sphere | 1269.2539 | 30 | 1.56019 |  |
| 7 | sphere | -1392.044 | 366.83229 | air |  |
| 8 | sphere | -269.86608 | 15 | 1.56019 |  |
| 9 | sphere | -2727.507 | 70 | air |  |
| 10 | sphere | infinity | 0 | air |  |
| 11 | sphere | -443.32063 | -70 | mirror | concave mirror |
| 12 | sphere | -2727.5073 | -15 | 1.56019 |  |
| 13 | sphere | -269.86608 | -366.83229 | air |  |
| 14 | sphere | -1392.0438 | -30 | 1.56019 |  |
| 15 | sphere | 1269.254 | -124.15981 | air |  |
| 16 | sphere | 409.99148 | -15 | 1.56019 |  |
| 17 | sphere | 1182.856 | -255.01123 | air |  |
| 18 | sphere | -579.11541 | -40 | 1.50138 |  |
| 19 | sphere | 1140.265 | -98.93633 | air |  |
| 20 | sphere | infinity | 73.73678 | mirror | plane mirror |
| 21 | even asphere | -1617.551 | 30 | 1.56019 |  |
| 22 | sphere | -946.74609 | 0.1 | air |  |
| 23 | sphere | 443.20483 | 30 | 1.50138 |  |
| 24 | sphere | -613.15563 | 5 | air |  |
| 25 | sphere | -1133.726 | 24 | 1.56019 |  |
| 26 | sphere | 624.49548 | 10.94895 | air |  |
| 27 | sphere | -718.16831 | 24 | 1.56019 |  |
| 28 | sphere | 413.72496 | 14.47012 | air |  |
| 29 | sphere | 568.99448 | 30 | 1.50138 |  |
| 30 | sphere | -356.83594 | 2.54622 | air |  |
| 31 | sphere | -303.6646 | 35 | 1.56019 |  |
| 32 | sphere | -748.52031 | 0.1 | air |  |
| 33 | sphere | 1067.1791 | 35 | 1.50138 |  |
| 34 | sphere | -916.15492 | 732.19624 | air |  |
| 35 | sphere | 639.63609 | 40 | 1.56019 |  |
| 36 | sphere | -1837.83 | 1 | air |  |
| 37 | sphere | infinity | 32.10226 | air | stop |
| 38 | sphere | 851.14867 | 30 | 1.56019 |  |
| 39 | sphere | 596.88123 | 1.26 | air |  |
| 40 | sphere | 256.43786 | 50 | 1.50138 |  |
| 41 | sphere | 4113.7562 | 18.94853 | air |  |
| 42 | sphere | -477.89543 | 88.37165 | 1.56019 |  |
| 43 | sphere | -606.10781 | 0.51272 | air |  |
| 44 | sphere | 690.95035 | 32.52509 | 1.50138 |  |
| 45 | sphere | -3442.72 | 0.36748 | air |  |
| 46 | sphere | 153.43477 | 69.82314 | 1.56019 |  |
| 47 | sphere | 132.23252 | 14.68969 | air |  |
| 48 | sphere | 145.32257 | 45.19542 | 1.56019 |  |
| 49 | sphere | 1541.2643 | 4.2 | air |  |
| 50 | sphere | -1123.784 | 22.68 | 1.56019 |  |
| 51 | sphere | 1762.6893 | 1.91993 | air |  |
| 52 | sphere | 685.77175 | 31.1423 | 1.56019 |  |
| 53 | sphere | 958.60472 | 2.25212 | air |  |
| 54 | sphere | 399.11389 | 31.27391 | 1.56019 |  |
| 55 | sphere | 5403.6305 | 15 | air |  |
| 56 | sphere | infinity |  |  | image |

The number in the material column is the index at 193.4 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 21 | 0 | -2.389E-09 | -4.7113E-15 | -2.0522E-19 | 8.3649E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.6. The one at the object is
  calculated with the magnification.
- Field: 72 mm is the largest height on the mask.
- Straight drawing: the patent folds the light with plane mirrors. The table is drawn straight,
  without the angles.
- With NA 0.6 the path difference on the axis is 0.05 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
