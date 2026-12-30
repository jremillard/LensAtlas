# Lithography lens for 193 nm with two concave mirrors, 4 times smaller, NA 0.45

- lens: US5636066A/table-7
- source: US5636066A
- example: Fourth embodiment, third example, Table 7, FIG. 31, in text.md
- type: lithography, mirrors and lenses
- elements: 29
- surfaces: sphere, mirror
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.45
- wavelength_um: 0.193
- reading: AI

## Description

A lens with mirrors for making chips, by Nikon. Two concave mirrors and 27 lenses of quartz glass.
The light makes an image on the way, just where a plane mirror has a small hole. It goes through the
hole once and is turned aside by the mirror the other time, so no beam splitter is needed.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 193 nm, the wavelength of the patent: SiO2 1.561.

## System

- Object at a distance of 10 from surface 1.
- Stop: not given in the text. Use surface 38. No expected value depends on it.
- Numerical aperture at the object 0.1125.
- Field: object heights up to 20.
- Image: surface 61, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -71.38 | 8 | SiO2 |  |
| 2 | sphere | -61.85 | 35 | air |  |
| 3 | sphere | 231.03 | 6 | SiO2 |  |
| 4 | sphere | 71.51 | 35 | air |  |
| 5 | sphere | 4288.57 | 12 | SiO2 |  |
| 6 | sphere | -77.96 | 33.1 | air |  |
| 7 | sphere | 552.21 | 6 | SiO2 |  |
| 8 | sphere | 78.03 | 170 | air |  |
| 9 | sphere | -140.25 | 10 | SiO2 |  |
| 10 | sphere | -215.61 | 39.9 | air |  |
| 11 | sphere | -186.04 | -39.9 | mirror | concave mirror |
| 12 | sphere | -215.61 | -10 | SiO2 |  |
| 13 | sphere | -140.25 | -125 | air |  |
| 14 | sphere | 16.54 | -5 | SiO2 |  |
| 15 | sphere | 72.83 | -0.3 | air |  |
| 16 | sphere | 638.23 | -10 | SiO2 |  |
| 17 | sphere | 33.2 | -5 | air |  |
| 18 | sphere | 23.16 | -5 | SiO2 |  |
| 19 | sphere | 36.09 | -0.3 | air |  |
| 20 | sphere | 592.11 | -11 | SiO2 |  |
| 21 | sphere | 56.28 | -0.3 | air |  |
| 22 | sphere | -2342.59 | -7 | SiO2 |  |
| 23 | sphere | -97.46 | -7 | air |  |
| 24 | sphere | 363.12 | -11 | SiO2 |  |
| 25 | sphere | 104.21 | -0.5 | air |  |
| 26 | sphere | 1285.64 | -11 | SiO2 |  |
| 27 | sphere | 166.22 | -0.3 | air |  |
| 28 | sphere | -116.73 | -15 | SiO2 |  |
| 29 | sphere | 222.57 | -50 | air |  |
| 30 | sphere | -945.64 | -14 | SiO2 |  |
| 31 | sphere | 133.9 | -8 | air |  |
| 32 | sphere | -172.29 | -11 | SiO2 |  |
| 33 | sphere | 944.95 | -0.5 | air |  |
| 34 | sphere | -99.77 | -11.2 | SiO2 |  |
| 35 | sphere | -319.67 | -4 | air |  |
| 36 | sphere | 143.57 | -9 | SiO2 |  |
| 37 | sphere | 2409.53 | -0.3 | air |  |
| 38 | sphere | -54.72 | -10 | SiO2 |  |
| 39 | sphere | -56.03 | -5 | air |  |
| 40 | sphere | 61.33 | -4 | SiO2 |  |
| 41 | sphere | -45.57 | -1.5 | air |  |
| 42 | sphere | -50.21 | -12 | SiO2 |  |
| 43 | sphere | 46.06 | -0.3 | air |  |
| 44 | sphere | -26.02 | -7.5 | SiO2 |  |
| 45 | sphere | -113.79 | -127.3 | air |  |
| 46 | sphere | 130.37 | -10 | SiO2 |  |
| 47 | sphere | 279.95 | -35.9 | air |  |
| 48 | sphere | 167.11 | 35.9 | mirror | concave mirror |
| 49 | sphere | 279.95 | 10 | SiO2 |  |
| 50 | sphere | 130.37 | 184.6 | air |  |
| 51 | sphere | 102.7 | 8 | SiO2 |  |
| 52 | sphere | 298.78 | 0.5 | air |  |
| 53 | sphere | 31.06 | 8 | SiO2 |  |
| 54 | sphere | 30.01 | 7 | air |  |
| 55 | sphere | 56.85 | 7.5 | SiO2 |  |
| 56 | sphere | 140.95 | 5 | air |  |
| 57 | sphere | -92.02 | 7 | SiO2 |  |
| 58 | sphere | -103.29 | 0.5 | air |  |
| 59 | sphere | 24.55 | 8 | SiO2 |  |
| 60 | sphere | 51.79 | 12 | air |  |
| 61 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.561. A mirror sends the light back into the material in front
of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.45 |  | 0.0045 | printed | text |
| image | paraxial image behind the last surface of the table |  | 12 | mm | 0.25 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that the image side is telecentric. With the stop
  at surface 38 the middle rays reach the image nearly straight, so that is the best guess.
- The table of the patent is unfolded: behind each concave mirror the light goes on in the same
  direction, and a row with an infinite radius stands for the mirror. Here the light really turns
  back, so the signs behind a mirror are changed and the extra row is left out.
- The light is folded by two plane mirrors with holes. They stand at the images inside the lens and
  let the light through there. The table does not show this.
- The index of quartz glass at 193 nm is printed in the text.
- The table has only two decimals for the radii and one for the distances. So the image lies at
  12.09 mm instead of the printed 12 mm, and the magnification is 0.2492 instead of 0.25.
- Aperture: the numerical aperture 0.45 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives this object height.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.6 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
