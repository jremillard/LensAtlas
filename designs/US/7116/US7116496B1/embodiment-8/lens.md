# Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.365, table 8

- lens: US7116496B1/embodiment-8
- source: US7116496B1
- example: Table 8, in text.md
- type: lithography, mirrors and lenses
- elements: 5
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 1.0
- numerical_aperture: 0.365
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

- Object at a distance of 11.3509 from surface 1.
- Stop: surface 9.
- Numerical aperture at the object 0.365.
- Field: image heights up to 57.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 80 | 1.627429 |  |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | infinity | 51 | 1.474541 |  |
| 4 | sphere | -175.21 | 0 | air |  |
| 5 | sphere | -175.21 | 23 | 1.619289 |  |
| 6 | even asphere | -294.442 | 6.8644 | air |  |
| 7 | even asphere | -289.633 | 163 | 1.559597 |  |
| 8 | sphere | -321.517 | 864.7848 | air |  |
| 9 | even asphere | -1203.387 | -864.7848 | mirror | concave mirror, stop |
| 10 | sphere | -321.517 | -163 | 1.559597 | way back |
| 11 | even asphere | -289.633 | -6.8644 | air | way back |
| 12 | even asphere | -294.442 | -23 | 1.619289 | way back |
| 13 | sphere | -175.21 | 0 | air | way back |
| 14 | sphere | -175.21 | -51 | 1.474541 | way back |
| 15 | sphere | infinity | 0 | air | way back |
| 16 | sphere | infinity | -80 | 1.627429 | way back |
| 17 | sphere | infinity | -11.3509 | air | way back |
| 18 | sphere | infinity |  |  | image |

The number in the material column is the index at 365 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 3.29229E-09 | 4.47452E-14 | 2.30196E-18 | -1.82555E-23 | 3.71228E-27 |
| 7 | 0 | 2.56224E-09 | 3.75856E-14 | 2.25175E-18 | -2.22294E-23 | 3.60983E-27 |
| 9 | 0 | 1.58199E-13 | 9.40171E-19 | 2.63048E-24 | 0 | 0 |
| 11 | 0 | 2.56224E-09 | 3.75856E-14 | 2.25175E-18 | -2.22294E-23 | 3.60983E-27 |
| 12 | 0 | 3.29229E-09 | 4.47452E-14 | 2.30196E-18 | -1.82555E-23 | 3.71228E-27 |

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
- Index at 365 nm: calculated from the glass names of the table (BSM51Y, Fused Silica, PBL25Y,
  PBL6Y). The lens is made for several lines of mercury.
- Aperture and field: the patent gives ranges, and the largest NA belongs to the smallest field. NA
  0.365 with field heights up to 57 mm is used.
- With NA 0.365 the path difference on the axis is 0.0045 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
