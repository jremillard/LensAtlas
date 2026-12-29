# Catadioptric zoom microscope for wafer inspection, NA 0.9, 36 to 100 times

- lens: US7136159B2/table-10
- source: US7136159B2
- example: TABLE-US-00010, FIG. 41, in text.md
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
detector stands still.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 266 nm.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 35.
- Aperture: numerical aperture at the specimen, see the table.
- Field: image heights up to 0.5.
- Image: surface 48, plane.

| position | object distance | d6 | d12 | numerical aperture |
|---|---|---|---|---|
| 1 | 30 | 339.659737 | 274.177371 | 0.9 |
| 2 | 152.396279 | 298.11454 | 193.326289 | 0.9 |
| 3 | 318.839746 | 279.997392 | 44.99997 | 0.9 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -46.843442 | 4 | 1.462093 |  |
| 2 | sphere | 67.017379 | 0.999804 | air |  |
| 3 | sphere | 122.003494 | 7 | 1.499683 |  |
| 4 | sphere | -34.944144 | 4.496612 | air |  |
| 5 | sphere | -42.883889 | 4 | 1.462093 |  |
| 6 | sphere | -1585.7 | d6 | air |  |
| 7 | sphere | -657.423731 | 9 | 1.462093 |  |
| 8 | sphere | -67.124645 | 0.999689 | air |  |
| 9 | sphere | -70.48455 | 6 | 1.499683 |  |
| 10 | sphere | 102.732012 | 28.382549 | air |  |
| 11 | sphere | 170.942101 | 13 | 1.462093 |  |
| 12 | sphere | -126.768482 | d12 | air |  |
| 13 | sphere | 103.846671 | 5 | 1.499683 |  |
| 14 | sphere | 57.151413 | 3.5 | air |  |
| 15 | sphere | 113.406488 | 7 | 1.499683 |  |
| 16 | sphere | -149.254887 | 58.301706 | air |  |
| 17 | sphere | 41.730749 | 14.904897 | 1.499683 |  |
| 18 | sphere | 17.375347 | 11.364798 | air |  |
| 19 | sphere | -22.828011 | 5.892666 | 1.499683 |  |
| 20 | sphere | -57.773872 | 1 | air |  |
| 21 | sphere | 174.74018 | 7 | 1.499683 |  |
| 22 | sphere | -48.056749 | 4 | air |  |
| 23 | sphere | 24.02338 | 11.5 | 1.499683 |  |
| 24 | sphere | -1039.4 | 4.198255 | air |  |
| 25 | sphere | -43.531092 | 5 | 1.499683 |  |
| 26 | sphere | -197.030499 | 1 | air |  |
| 27 | sphere | 45.618003 | 29.827305 | 1.499683 |  |
| 28 | sphere | -81.744432 | 1.662262 | air |  |
| 29 | sphere | 17.258988 | 4 | 1.462093 |  |
| 30 | sphere | -31.010978 | 0.315372 | air |  |
| 31 | sphere | -24.055515 | 2 | 1.499683 |  |
| 32 | sphere | 5.602559 | 0.02 | air |  |
| 33 | sphere | 5.602559 | 8.318486 | 1.462093 |  |
| 34 | sphere | -24.871116 | 7.710304 | air |  |
| 35 | sphere | infinity | 8.328925 | air | stop |
| 36 | sphere | 85 | 11 | 1.499683 |  |
| 37 | sphere | 70.542512 | 29.938531 | air |  |
| 38 | sphere | 1651.4 | 10 | 1.499683 |  |
| 39 | sphere | infinity | -10 | mirror | mirror coating on the back of the last lens |
| 40 | sphere | 1651.4 | -29.938531 | air |  |
| 41 | sphere | 70.542512 | -11 | 1.499683 |  |
| 42 | sphere | 85 | -8.328925 | air |  |
| 43 | sphere | 74.648515 | 8.328925 | mirror | concave mirror |
| 44 | sphere | 85 | 11 | 1.499683 |  |
| 45 | sphere | 70.542512 | 29.938531 | air |  |
| 46 | sphere | 1651.4 | 10 | 1.499683 |  |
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
