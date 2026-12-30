# Lens with mirror for 157 nm wafer scanners, NA 0.65, embodiment 3

- lens: US6707616B1/embodiment-3
- source: US6707616B1
- example: Embodiment 3, Table 3, in text.md
- type: lithography lens
- elements: 12
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.65
- wavelength_um: 0.1576
- reading: AI

## Description

A projection lens by Nikon that copies the mask onto the wafer four times smaller, with the light of
a fluorine laser. The light passes three lenses and a concave mirror. Two of the lenses are close to
the mask and one is close to the mirror, and the light passes them again on the way back. Two flat
mirrors turn the light to six more lenses, which make the reduced picture on the wafer.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 157.6 nm, the only one of the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 20 from surface 1.
- Stop: surface 22.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 16.4.
- Image: surface 29, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 10 | 1.56 | P1 |
| 2 | sphere | infinity | 21.056466 | air |  |
| 3 | even asphere | -410.25845 | 19.2 | 1.56 | L1 |
| 4 | sphere | 7622.04648 | 97.81442 | air |  |
| 5 | sphere | 442.0584 | 38 | 1.56 | L2 |
| 6 | even asphere | -460.79557 | 637.333293 | air |  |
| 7 | even asphere | -181.36058 | 24 | 1.56 | L3 |
| 8 | sphere | -2202.35929 | 34.55979 | air |  |
| 9 | sphere | -295.90336 | -34.55979 | mirror | mirror M1 |
| 10 | sphere | -2202.35929 | -24 | 1.56 | L3 |
| 11 | even asphere | -181.36058 | -637.333293 | air |  |
| 12 | even asphere | -460.79557 | -38 | 1.56 | L2 |
| 13 | sphere | 442.0584 | -8.6 | air |  |
| 14 | sphere | infinity | 410 | mirror | mirror M2 |
| 15 | sphere | infinity | -107.846514 | mirror | mirror M3 |
| 16 | even asphere | -271.59461 | -40 | 1.56 | L4 |
| 17 | sphere | -294.15246 | -221.080055 | air |  |
| 18 | sphere | -736.15276 | -50 | 1.56 | L5 |
| 19 | even asphere | 534.11818 | -63.960648 | air |  |
| 20 | sphere | -178.13615 | -46 | 1.56 | L6 |
| 21 | even asphere | -558.0763 | -31.709633 | air |  |
| 22 | sphere | infinity | -107.125047 | air | stop |
| 23 | sphere | -124.45291 | -40 | 1.56 | L7 |
| 24 | even asphere | -701.0149 | -2.857325 | air |  |
| 25 | sphere | -187.95248 | -35 | 1.56 | L8 |
| 26 | sphere | -535.34602 | -0.651637 | air |  |
| 27 | sphere | -195.99609 | -46.806762 | 1.56 | L9 |
| 28 | even asphere | 7665.52661 | -6.232089 | air |  |
| 29 | sphere | infinity |  |  | image |

All lenses are of calcium fluoride. The number is the index at 157.6 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -4.64328E-09 | 2.89652E-13 | 8.76203E-18 | -1.01393E-22 |
| 6 | 0 | 6.5555E-09 | 7.5069E-14 | -3.75816E-19 | -2.75978E-24 |
| 7 | 0 | 9.47631E-09 | 2.4789E-13 | 3.74299E-18 | 2.6394E-22 |
| 11 | 0 | 9.47631E-09 | 2.4789E-13 | 3.74299E-18 | 2.6394E-22 |
| 12 | 0 | 6.5555E-09 | 7.5069E-14 | -3.75816E-19 | -2.75978E-24 |
| 16 | 0 | 4.27427E-09 | 4.11417E-14 | 2.04209E-19 | -7.10805E-24 |
| 19 | 0 | 5.64196E-09 | -3.62399E-16 | -2.63491E-18 | 4.20225E-23 |
| 21 | 0 | -3.14496E-08 | 1.85759E-14 | -1.61021E-18 | -4.15788E-22 |
| 24 | 0 | -3.37626E-08 | 1.60965E-13 | -7.35123E-18 | 4.41992E-22 |
| 28 | 0 | -1.52895E-07 | -6.65509E-11 | 9.88785E-14 | -5.20573E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.0001 | printed | table |
| image | image distance from the last surface |  | -6.232089 | mm | 0.005 | printed | table, distance to the wafer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent office mixes up 3 and 8 in many numbers and has lost minus signs of
  exponents (10^13 instead of 10^-13). Lens group and mirror are passed twice, so many numbers are
  printed twice and show which one is right. The minus signs of the exponents were put back.
- Surface 19: the text has thickness -68.960648, right is -63.960648. Surface 27: -40.806762, right
  is -46.806762. Surface 9: radius -295.90836, right is -295.90336. With them image distance
  (-6.2323), magnification (0.250000) and the path difference (0.013 waves) all fit.
- Surface 7: printed as -181.36058 and on the way back as -181.86058; the table of aspheres has the
  first. Surface 6: thickness 637.333293 and 637.888298; the first fits. Surface 8: -2202.85929 and
  -2202.35929; the second is used.
- Surface 28: thickness printed without its minus sign.
- Asphere of surfaces 6 and 12: A6 is printed with 10^-18, right is 10^-13.
- The flat mirrors stand at 45 degrees in the real lens. They are written here as mirrors square to
  the axis, as in the table.
- Path difference with these numbers: 0.013 waves rms on the axis, 0.021 at 10.5 mm and 0.085 at
  17.5 mm image height.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Field: the text gives an exposed area of 25 x 6.6 mm on the wafer whose near edge is 4 mm away
  from the axis. Its corners are 16.4 mm away from the axis. The table is sharp up to 17.5 mm.
