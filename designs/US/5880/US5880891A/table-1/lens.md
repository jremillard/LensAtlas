# Lithography lens with a concave mirror, 193 nm, NA 0.7

- lens: US5880891A/table-1
- source: US5880891A
- example: Table 1, in text.md
- type: lithography, mirrors and lenses
- elements: 19
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.7
- wavelength_um: 0.1933
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 193 nm, by Carl Zeiss, from the patent
"High-resolution high-apertured objective". A beam splitter cube sends the light to a concave
aspheric mirror and on to the wafer. All lenses are of quartz.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 193.3 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 111.81 from surface 1.
- Stop: surface 21.
- Numerical aperture at the object 0.175.
- Field: image heights up to 13.46.
- Image: surface 38, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 571.3 | 25.84 | 1.560326 |  |
| 2 | sphere | -220.45 | 17.32 | air |  |
| 3 | sphere | -215.16 | 12.41 | 1.560326 |  |
| 4 | sphere | 762.94 | 114.98 | air |  |
| 5 | sphere | infinity | 100 | air |  |
| 6 | sphere | 326.54 | 30.46 | 1.560326 |  |
| 7 | sphere | -15991.4 | 1.08 | air |  |
| 8 | sphere | 295.05 | 18.88 | 1.560326 |  |
| 9 | sphere | 166.26 | 39.75 | air |  |
| 10 | sphere | 197.82 | 37.8 | 1.560326 |  |
| 11 | sphere | 1373.9 | 48.16 | air |  |
| 12 | sphere | -407.42 | 23.18 | 1.560326 |  |
| 13 | sphere | -328.4 | 18.07 | air |  |
| 14 | sphere | 420.97 | 13.36 | 1.560326 |  |
| 15 | sphere | 143.03 | 38.46 | air |  |
| 16 | sphere | infinity | 100.47 | 1.560326 |  |
| 17 | sphere | infinity | 87.21 | 1.560326 |  |
| 18 | sphere | infinity | 2.04 | air |  |
| 19 | sphere | infinity | 5.1 | 1.560326 |  |
| 20 | sphere | infinity | 15.77 | air |  |
| 21 | even asphere | -365.14 | -15.77 | mirror | concave mirror, stop |
| 22 | sphere | infinity | -5.1 | 1.560326 |  |
| 23 | sphere | infinity | -2.04 | air |  |
| 24 | sphere | infinity | -174.42 | 1.560326 |  |
| 25 | sphere | infinity | -1.02 | air |  |
| 26 | sphere | -219.5 | -16.42 | 1.560326 |  |
| 27 | sphere | 1096.48 | -0.76 | air |  |
| 28 | sphere | -126.12 | -11.66 | 1.560326 |  |
| 29 | sphere | -165 | -0.76 | air |  |
| 30 | sphere | -105.25 | -25.65 | 1.560326 |  |
| 31 | sphere | -85.75 | -4.38 | air |  |
| 32 | sphere | -153.52 | -9.69 | 1.560326 |  |
| 33 | sphere | -3048.63 | -0.51 | air |  |
| 34 | sphere | -177.01 | -7.06 | 1.560326 |  |
| 35 | sphere | -98.28 | -1.29 | air |  |
| 36 | sphere | -112.73 | -14.71 | 1.560326 |  |
| 37 | sphere | -597.26 | -4.306271 | air |  |
| 38 | sphere | infinity |  |  | image |

The number in the material column is the index at 193.3 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 21 | 0 | 1.75861E-10 | 2.67922E-14 | 1.74598E-18 | -6.06697E-23 | 7.69485E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.7. The one at the object is
  calculated with the magnification.
- Field: 26 mm x 7 mm on the wafer. Half the diagonal is 13.46 mm.
- Straight drawing: the beam splitter cube folds the light. The table is drawn straight, so its 45
  degree face is a plane without angle in the glass.
- Index of the quartz at 193.3 nm: 1.560326, the usual value. The patent does not print it.
- Stop: the text puts it between the beam splitter and the concave mirror, or on the mirror. The
  mirror is taken.
- Last thickness: the patent prints 4.28. The paraxial image of the table lies at 4.3063, and the
  last thickness is that.
- With NA 0.7 the path difference on the axis is 4.5 wavelengths. The aspheric mirror and the lenses
  are printed with two decimals.
- The table was read by an AI from the text of the patent and traced before it was taken.
