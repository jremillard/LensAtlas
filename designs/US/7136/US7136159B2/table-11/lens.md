# Catadioptric zoom microscope for wafer inspection, NA 0.9, 36 to 100 times

- lens: US7136159B2/table-11
- source: US7136159B2
- example: TABLE-US-00011, FIG. 42, in text.md
- type: microscope system
- elements: 24
- surfaces: sphere, mirror
- materials: fused silica and calcium fluoride
- configurations: 3
- object: finite
- numerical_aperture: 0.9
- wavelength_um: 0.266
- reading: AI

## Description

A complete microscope for looking for defects on semiconductor wafers with ultraviolet light, by
KLA-Tencor, from the patent "Excimer laser inspection system". Two groups that move change the
magnification from 36 to 100 times. A mirror objective with a numerical aperture of 0.9 looks at the
wafer. Fused silica and calcium fluoride together keep the picture sharp from 200 nm to 400 nm. The
detector moves with the magnification.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 266 nm.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 23.
- Aperture: numerical aperture at the specimen, see the table.
- Field: image heights up to 0.5.
- Image: surface 48, plane.

| position | object distance | d12 | numerical aperture |
|---|---|---|---|
| 1 | 110.00495 | 202.434836 | 0.9 |
| 2 | 405.37166 | 108.230318 | 0.9 |
| 3 | 785.131189 | 64.650627 | 0.9 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 73.156621 | 5 | 1.462093 |  |
| 2 | sphere | -609.638437 | 18.230155 | air |  |
| 3 | sphere | -30.30309 | 3.5 | 1.462093 |  |
| 4 | sphere | 44.361656 | 4 | air |  |
| 5 | sphere | -51.318999 | 7.765282 | 1.499683 |  |
| 6 | sphere | -23.231195 | 1.564401 | air |  |
| 7 | sphere | -119.756315 | 4 | 1.462093 |  |
| 8 | sphere | 40.002701 | 12.019418 | air |  |
| 9 | sphere | 54.594789 | 10 | 1.462093 |  |
| 10 | sphere | -28.923744 | 0.1 | air |  |
| 11 | sphere | -29.957411 | 5 | 1.499683 |  |
| 12 | sphere | -156.281481 | d12 | air |  |
| 13 | sphere | 188.66477 | 4.5 | 1.499683 |  |
| 14 | sphere | 56.034008 | 3.5 | air |  |
| 15 | sphere | 214.3953 | 6 | 1.499683 |  |
| 16 | sphere | -79.842174 | 62.685096 | air |  |
| 17 | sphere | 29.721624 | 10 | 1.499683 |  |
| 18 | sphere | 18.52992 | 11.40639 | air |  |
| 19 | sphere | -23.406055 | 5.864347 | 1.499683 |  |
| 20 | sphere | -46.076628 | 1 | air |  |
| 21 | sphere | 94.310969 | 7 | 1.499683 |  |
| 22 | sphere | -75.041727 | 4 | air |  |
| 23 | sphere | 23.509091 | 11.5 | 1.499683 | stop |
| 24 | sphere | -399.710365 | 4.516455 | air |  |
| 25 | sphere | -42.987793 | 10 | 1.499683 |  |
| 26 | sphere | -217.407455 | 12.083912 | air |  |
| 27 | sphere | 24.940148 | 10 | 1.462093 |  |
| 28 | sphere | -177.604306 | 0.1 | air |  |
| 29 | sphere | 24.508018 | 10 | 1.462093 |  |
| 30 | sphere | -54.909641 | 0.66488 | air |  |
| 31 | sphere | -16.389836 | 2 | 1.499683 |  |
| 32 | sphere | 4.296836 | 0.02 | air |  |
| 33 | sphere | 4.296836 | 3 | 1.462093 |  |
| 34 | sphere | -14.014264 | 7 | air |  |
| 35 | sphere | infinity | 11.160093 | air | picture in between |
| 36 | sphere | 102.631452 | 11 | 1.499683 |  |
| 37 | sphere | 84.741293 | 27.845569 | air |  |
| 38 | sphere | 1147 | 10 | 1.499683 |  |
| 39 | sphere | infinity | -10 | mirror | mirror coating on the back of the last lens |
| 40 | sphere | 1147 | -27.845569 | air |  |
| 41 | sphere | 84.741293 | -11 | 1.499683 |  |
| 42 | sphere | 102.631452 | -11.160093 | air |  |
| 43 | sphere | 75.033466 | 11.160093 | mirror | concave mirror |
| 44 | sphere | 102.631452 | 11 | 1.499683 |  |
| 45 | sphere | 84.741293 | 27.845569 | air |  |
| 46 | sphere | 1147 | 10 | 1.499683 |  |
| 47 | sphere | infinity | 1.5 | air |  |
| 48 | sphere | infinity |  |  | image |

The number in the material column is the index at 266 nm: 1.499683 is fused silica and 1.462093 is
calcium fluoride.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | magnification | position 1 | 0.027778 |  | 0.0001111 | printed | table, printed as 36 x |
| image_1 | distance from the last surface to the paraxial image | position 1 | 1.5 | mm | 0.003 | printed | last distance of the table |
| magnification_2 | magnification | position 2 | 0.015625 |  | 6.25e-05 | printed | table, printed as 64 x |
| image_2 | distance from the last surface to the paraxial image | position 2 | 1.5 | mm | 0.003 | printed | last distance of the table |
| magnification_3 | magnification | position 3 | 0.01 |  | 4e-05 | printed | table, printed as 100 x |
| image_3 | distance from the last surface to the paraxial image | position 3 | 1.5 | mm | 0.003 | printed | last distance of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is printed from the detector to the wafer, and the light is traced this way. So the
  detector is the object, the wafer is the image, and the magnification is 1/36 to 1/100.
- Index: the patent names the materials but prints no index for this table. The indices follow from
  the usual dispersion formulas of fused silica and calcium fluoride. Between 200 nm and 400 nm the
  picture stays within 0.0015 mm of the printed distance of 1.5 mm, so the wavelength 266 nm is only
  a choice.
- Field: half of the 1 mm field on the wafer in the table header.
- The table was read by an AI from the text of the patent and traced before it was taken.
