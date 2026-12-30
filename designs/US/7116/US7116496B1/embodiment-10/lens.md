# Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.5, table 10

- lens: US7116496B1/embodiment-10
- source: US7116496B1
- example: Table 10, in text.md
- type: lithography, mirrors and lenses
- elements: 5
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 1.0
- numerical_aperture: 0.5
- wavelength_um: 0.365
- reading: AI

## Description

A lens for steppers that copy the mask at its own size with the lines of mercury, by Ultratech, from
the patent "High NA large-field unit-magnification projection optical system". The light passes a
prism and a group of lenses, turns back at a concave mirror and passes them again.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 365 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 5.5 from surface 1.
- Stop: surface 9.
- Numerical aperture at the object 0.5.
- Field: image heights up to 63.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 100 | 1.627429 |  |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | infinity | 53.7328 | 1.474541 |  |
| 4 | sphere | -183.807 | 0 | air |  |
| 5 | sphere | -183.807 | 34.1225 | 1.602174 |  |
| 6 | even asphere | -387.935 | 10.33 | air |  |
| 7 | even asphere | -386.276 | 165.1499 | 1.579311 |  |
| 8 | sphere | -355.356 | 951.1648 | air |  |
| 9 | even asphere | -1319.027 | -951.1648 | mirror | concave mirror, stop |
| 10 | sphere | -355.356 | -165.1499 | 1.579311 | way back |
| 11 | even asphere | -386.276 | -10.33 | air | way back |
| 12 | even asphere | -387.935 | -34.1225 | 1.602174 | way back |
| 13 | sphere | -183.807 | 0 | air | way back |
| 14 | sphere | -183.807 | -53.7328 | 1.474541 | way back |
| 15 | sphere | infinity | 0 | air | way back |
| 16 | sphere | infinity | -100 | 1.627429 | way back |
| 17 | sphere | infinity | -5.5 | air | way back |
| 18 | sphere | infinity |  |  | image |

The number in the material column is the index at 365 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 2.70077E-09 | 1.82932E-14 | -5.29905E-20 | 2.0671E-23 | -1.83423E-28 |
| 7 | 0 | 2.07134E-09 | 1.5002E-14 | -3.86833E-20 | 1.67858E-23 | -1.55791E-28 |
| 9 | 0 | -6.07519E-13 | -2.81197E-19 | 2.59956E-25 | 0 | 0 |
| 11 | 0 | 2.07134E-09 | 1.5002E-14 | -3.86833E-20 | 1.67858E-23 | -1.55791E-28 |
| 12 | 0 | 2.70077E-09 | 1.82932E-14 | -5.29905E-20 | 2.0671E-23 | -1.83423E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 1 |  | 0.004 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the patent ends at the mirror. The way back through the same surfaces was added here.
- Straight drawing: the prisms fold the light to the mask and to the wafer. In the table they are a
  plate of glass, as in the patent.
- Index at 365 nm: calculated from the glass names of the table (BSM51Y, Fused Silica, PBL1Y,
  PBL26Y). The lens is made for several lines of mercury.
- Aperture and field: the patent gives ranges, and the largest NA belongs to the smallest field. NA
  0.5 with field heights up to 63 mm is used.
- With NA 0.5 the path difference on the axis is 0.036 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
