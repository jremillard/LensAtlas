# Lithography lens for 193 nm with one concave mirror, 4 times smaller, NA 0.3

- lens: US5636066A/table-2
- source: US5636066A
- example: Second embodiment, Table 2, FIG. 12, in text.md
- type: lithography, mirrors and lenses
- elements: 23
- surfaces: sphere, mirror
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.3
- wavelength_um: 0.193
- reading: AI

## Description

A lens with mirrors for making chips, by Nikon. One concave mirror and 22 lenses of quartz glass.
The light makes an image on the way, just where a plane mirror has a small hole. It goes through the
hole once and is turned aside by the mirror the other time, so no beam splitter is needed.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 193 nm, the wavelength of the patent: SiO2 1.561.

## System

- Object at a distance of 4 from surface 1.
- Stop: not given in the text. Use surface 25. No expected value depends on it.
- Numerical aperture at the object 0.075.
- Field: object heights up to 12.
- Image: surface 48, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 95.98 | 10 | SiO2 |  |
| 2 | sphere | 65.75 | 12 | air |  |
| 3 | sphere | 1434.55 | 7 | SiO2 |  |
| 4 | sphere | 60.07 | 11 | air |  |
| 5 | sphere | -23.22 | 10 | SiO2 |  |
| 6 | sphere | -27.51 | 0.3 | air |  |
| 7 | sphere | 251.93 | 8 | SiO2 |  |
| 8 | sphere | 51.85 | 8 | air |  |
| 9 | sphere | -68.4 | 7 | SiO2 |  |
| 10 | sphere | -66.6 | 51 | air |  |
| 11 | sphere | 763.14 | 15 | SiO2 |  |
| 12 | sphere | -105.25 | 2 | air |  |
| 13 | sphere | -2171.46 | 11 | SiO2 |  |
| 14 | sphere | -398.28 | 0.6 | air |  |
| 15 | sphere | 657.88 | 15 | SiO2 |  |
| 16 | sphere | -195.65 | 65 | air |  |
| 17 | sphere | -1397.29 | 14 | SiO2 |  |
| 18 | sphere | -159.18 | 8 | air |  |
| 19 | sphere | 238.03 | 11 | SiO2 |  |
| 20 | sphere | -292.91 | 0.5 | air |  |
| 21 | sphere | 90.28 | 11.2 | SiO2 |  |
| 22 | sphere | -713.33 | 4 | air |  |
| 23 | sphere | -101.29 | 9 | SiO2 |  |
| 24 | sphere | -216.96 | 0.3 | air |  |
| 25 | sphere | 48.77 | 10 | SiO2 |  |
| 26 | sphere | 43.54 | 5 | air |  |
| 27 | sphere | -112.55 | 4 | SiO2 |  |
| 28 | sphere | 21.6 | 1.5 | air |  |
| 29 | sphere | 204.26 | 12 | SiO2 |  |
| 30 | sphere | -34.05 | 0.3 | air |  |
| 31 | sphere | 24.14 | 7.5 | SiO2 |  |
| 32 | sphere | -42.62 | 140 | air |  |
| 33 | sphere | -131.63 | 10.5 | SiO2 |  |
| 34 | sphere | -280.63 | 5.2 | air |  |
| 35 | sphere | -143.16 | -5.2 | mirror | concave mirror |
| 36 | sphere | -280.63 | -10.5 | SiO2 |  |
| 37 | sphere | -131.63 | -175.6 | air |  |
| 38 | sphere | -99.65 | -8 | SiO2 |  |
| 39 | sphere | -856.91 | -0.5 | air |  |
| 40 | sphere | -34.4 | -8 | SiO2 |  |
| 41 | sphere | -28.44 | -7 | air |  |
| 42 | sphere | -44.86 | -7.5 | SiO2 |  |
| 43 | sphere | -115.52 | -5 | air |  |
| 44 | sphere | 79.28 | -7 | SiO2 |  |
| 45 | sphere | 66.11 | -0.5 | air |  |
| 46 | sphere | -22.09 | -8 | SiO2 |  |
| 47 | sphere | -18.08 | -11.9 | air |  |
| 48 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.561. A mirror sends the light back into the material in front
of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.0015 | printed | text |
| na_image | numerical aperture at the image | axis | 0.3 |  | 0.003 | printed | text |
| image | paraxial image behind the last surface of the table |  | -11.9 | mm | 0.25 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that the image side is telecentric. With the stop
  at surface 25 the middle rays reach the image nearly straight, so that is the best guess.
- The table of the patent is unfolded: behind each concave mirror the light goes on in the same
  direction, and a row with an infinite radius stands for the mirror. Here the light really turns
  back, so the signs behind a mirror are changed and the extra row is left out.
- The light is folded by a plane mirror with a hole. It stands at the image inside the lens and lets
  the light through there. The table does not show this.
- The index of quartz glass at 193 nm is printed in the text.
- The table has only two decimals for the radii and one for the distances. So the image lies at
  12.01 mm instead of the printed 11.9 mm, and the magnification is 0.2489 instead of 0.25.
- Aperture: the numerical aperture 0.3 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives this object height.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.3 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
