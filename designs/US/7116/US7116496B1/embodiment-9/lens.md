# Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.365, table 9

- lens: US7116496B1/embodiment-9
- source: US7116496B1
- example: Table 9, in text.md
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

- Object at a distance of 11.5085 from surface 1.
- Stop: surface 9.
- Numerical aperture at the object 0.365.
- Field: image heights up to 57.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 80 | 1.627429 |  |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | infinity | 47 | 1.535742 |  |
| 4 | sphere | -174.629 | 0 | air |  |
| 5 | sphere | -174.629 | 41.369 | 1.636044 |  |
| 6 | even asphere | -335.714 | 4.8062 | air |  |
| 7 | even asphere | -321.463 | 186.1886 | 1.559597 |  |
| 8 | sphere | -353.645 | 829.1278 | air |  |
| 9 | even asphere | -1206.872 | -829.1278 | mirror | concave mirror, stop |
| 10 | sphere | -353.645 | -186.1886 | 1.559597 | way back |
| 11 | even asphere | -321.463 | -4.8062 | air | way back |
| 12 | even asphere | -335.714 | -41.369 | 1.636044 | way back |
| 13 | sphere | -174.629 | 0 | air | way back |
| 14 | sphere | -174.629 | -47 | 1.535742 | way back |
| 15 | sphere | infinity | 0 | air | way back |
| 16 | sphere | infinity | -80 | 1.627429 | way back |
| 17 | sphere | infinity | -11.5085 | air | way back |
| 18 | sphere | infinity |  |  | image |

The number in the material column is the index at 365 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 3.47004E-09 | 7.72901E-14 | 1.6275E-18 | 9.06117E-23 | 2.40527E-27 |
| 7 | 0 | 2.97392E-09 | 7.94839E-14 | 1.77849E-18 | 9.53056E-23 | 2.75133E-27 |
| 9 | 0 | 6.65017E-13 | 1.71571E-18 | 3.99957E-24 | 0 | 0 |
| 11 | 0 | 2.97392E-09 | 7.94839E-14 | 1.77849E-18 | 9.53056E-23 | 2.75133E-27 |
| 12 | 0 | 3.47004E-09 | 7.72901E-14 | 1.6275E-18 | 9.06117E-23 | 2.40527E-27 |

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
- Index at 365 nm: calculated from the glass names of the table (BSL7Y, BSM51Y, PBL6Y, PBM8Y). The
  lens is made for several lines of mercury.
- Aperture and field: the patent gives ranges, and the largest NA belongs to the smallest field. NA
  0.365 with field heights up to 57 mm is used.
- With NA 0.365 the path difference on the axis is 0.0051 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
