# Lithography lens with a concave mirror and two images for 193 nm, NA 0.45

- lens: US5861997A/embodiment-2
- source: US5861997A
- example: Second embodiment, Table 2, in text.md
- type: lithography, mirrors and lenses
- elements: 30
- surfaces: sphere, mirror
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.45
- wavelength_um: 0.193
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Nikon, all of fused silica. A first
group makes an image near a small mirror. A concave mirror behind a few lenses makes a second image,
and a third group focuses it on the wafer.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 193 nm, the wavelength of the patent: SiO2 1.561.

## System

- Object at a distance of 33.7 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.1125.
- Field: object heights up to 60.
- Image: surface 64, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 115.59 | 24 | SiO2 |  |
| 2 | sphere | 206.01 | 3 | air |  |
| 3 | sphere | 82.23 | 15 | SiO2 |  |
| 4 | sphere | 64.61 | 51 | air |  |
| 5 | sphere | -65.23 | 6 | SiO2 |  |
| 6 | sphere | -487.74 | 6 | air |  |
| 7 | sphere | -187.92 | 36 | SiO2 |  |
| 8 | sphere | -85.94 | 24 | air |  |
| 9 | sphere | 256.51 | 42 | SiO2 |  |
| 10 | sphere | -210.33 | 7 | air |  |
| 11 | sphere | -296.05 | 30 | SiO2 |  |
| 12 | sphere | -182.85 | 6 | air |  |
| 13 | sphere | 176.46 | 13.4 | SiO2 |  |
| 14 | sphere | 87.59 | 36 | air |  |
| 15 | sphere | -72.74 | 18 | SiO2 |  |
| 16 | sphere | -182.58 | 3 | air |  |
| 17 | sphere | 292.35 | 36.1 | SiO2 |  |
| 18 | sphere | -177.49 | 17.6 | air |  |
| 19 | sphere | -204.01 | 30 | SiO2 |  |
| 20 | sphere | -157.05 | 87 | air |  |
| 21 | sphere | -277.13 | 27 | SiO2 |  |
| 22 | sphere | -163.85 | 64.8 | air |  |
| 23 | sphere | 318.99 | 24 | SiO2 |  |
| 24 | sphere | -732.51 | 26.8 | air |  |
| 25 | sphere | -115.97 | 18 | SiO2 |  |
| 26 | sphere | -335.19 | 12 | air |  |
| 27 | sphere | -827.23 | 33 | SiO2 |  |
| 28 | sphere | -159.61 | 3 | air |  |
| 29 | sphere | 93.92 | 24 | SiO2 |  |
| 30 | sphere | 1239.44 | 105 | air |  |
| 31 | sphere | infinity | 195.8 | air |  |
| 32 | sphere | -78.74 | 8.5 | SiO2 |  |
| 33 | sphere | -200.63 | 5.1 | air |  |
| 34 | sphere | -124.83 | -5.1 | mirror | concave mirror |
| 35 | sphere | -200.63 | -8.5 | SiO2 |  |
| 36 | sphere | -78.74 | -195.8 | air |  |
| 37 | sphere | infinity | -30 | air |  |
| 38 | sphere | -4302.84 | -18 | SiO2 |  |
| 39 | sphere | 160.56 | -3 | air |  |
| 40 | sphere | -111.38 | -18 | SiO2 |  |
| 41 | sphere | 1676.43 | -3 | air |  |
| 42 | sphere | -977.92 | -21 | SiO2 |  |
| 43 | sphere | -102.28 | -12 | air |  |
| 44 | sphere | 988.64 | -28.2 | SiO2 |  |
| 45 | sphere | 117.27 | -30.4 | air |  |
| 46 | sphere | -251.58 | -18 | SiO2 |  |
| 47 | sphere | 351.71 | -3 | air |  |
| 48 | sphere | -186.32 | -18 | SiO2 |  |
| 49 | sphere | -731.15 | -27 | air |  |
| 50 | sphere | 205.32 | -16.8 | SiO2 |  |
| 51 | sphere | 482.46 | -60.5 | air |  |
| 52 | sphere | 481.92 | -24.7 | SiO2 |  |
| 53 | sphere | 142.39 | -9 | air |  |
| 54 | sphere | 92.11 | -20.2 | SiO2 |  |
| 55 | sphere | 133.33 | -1.5 | air |  |
| 56 | sphere | -207.89 | -24 | SiO2 |  |
| 57 | sphere | 204.01 | -1.5 | air |  |
| 58 | sphere | -60.36 | -17.1 | SiO2 |  |
| 59 | sphere | -49.08 | -9 | air |  |
| 60 | sphere | -55.94 | -27 | SiO2 |  |
| 61 | sphere | -420.19 | -1.5 | air |  |
| 62 | sphere | -39.71 | -11.2 | SiO2 |  |
| 63 | sphere | -36.46 | -21 | air |  |
| 64 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.561. A mirror sends the light back into the material in front
of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.45 |  | 0.0045 | printed | text |
| image | paraxial image behind the last surface of the table |  | -21 | mm | 0.5 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that a stop can be set at the pupils inside the first and the third group and
  gives no place.
- The thicknesses are printed with one decimal only. Random changes inside the last digit give the
  same path difference of one to two wavelengths, so the table is right as far as it goes.
- The patent lists helper planes for the turn of the light. They are left out, and the mirror and
  the way back have their signs here.
- The patent turns the light with flat mirrors. Its table is drawn straight here, without the
  angles.
- Aperture: the numerical aperture 0.45 at the image is printed. The one at the object is this times
  the magnification.
- Field: printed as the object height.
- Check of the table: with the full aperture the light on the axis has path differences of about 1.1
  wavelengths at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
