# Lithography lens for 248 nm with two concave mirrors, 5 times smaller, NA 0.4

- lens: US5636066A/table-3
- source: US5636066A
- example: Third embodiment, first example, Table 3, FIG. 19, in text.md
- type: lithography, mirrors and lenses
- elements: 22
- surfaces: sphere, mirror
- materials: fused silica, calcium fluoride, one index each
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.4
- wavelength_um: 0.248
- reading: AI

## Description

A lens with mirrors for making chips, by Nikon. Two concave mirrors and 20 lenses of quartz glass
and calcium fluoride. The light makes an image on the way, just where a plane mirror has a small
hole. It goes through the hole once and is turned aside by the mirror the other time, so no beam
splitter is needed.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 248 nm, the wavelength of the patent: SiO2 1.508327 and CaF2 1.467845.

## System

- Object at a distance of 242.8 from surface 1.
- Stop: not given in the text. Use surface 29. No expected value depends on it.
- Numerical aperture at the object 0.08.
- Field: object heights up to 100.
- Image: surface 47, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 692.22 | 30 | SiO2 |  |
| 2 | sphere | 338.85 | 8 | air |  |
| 3 | sphere | 348.61 | 51 | SiO2 |  |
| 4 | sphere | -956.35 | 1 | air |  |
| 5 | sphere | 643.35 | 36 | SiO2 |  |
| 6 | sphere | 306.37 | 13 | air |  |
| 7 | sphere | 331.41 | 47 | SiO2 |  |
| 8 | sphere | 700.66 | 597 | air |  |
| 9 | sphere | 1680.47 | 30 | SiO2 |  |
| 10 | sphere | 487.83 | 40 | air |  |
| 11 | sphere | -832.45 | 60 | SiO2 |  |
| 12 | sphere | -424.04 | 100 | air |  |
| 13 | sphere | 4193.07 | 60 | SiO2 |  |
| 14 | sphere | -1389.72 | 19 | air |  |
| 15 | sphere | -697.68 | 40 | SiO2 |  |
| 16 | sphere | -1813.61 | 3 | air |  |
| 17 | sphere | 690.96 | 60 | SiO2 |  |
| 18 | sphere | 2468.91 | 890.2 | air |  |
| 19 | sphere | -828.71 | 34 | SiO2 |  |
| 20 | sphere | -3464.81 | 24 | air |  |
| 21 | sphere | -858.47 | -24 | mirror | concave mirror |
| 22 | sphere | -3464.81 | -34 | SiO2 |  |
| 23 | sphere | -828.71 | -1296.7 | air |  |
| 24 | sphere | 883.05 | -34 | SiO2 |  |
| 25 | sphere | 5743.26 | -24 | air |  |
| 26 | sphere | 833.2 | 24 | mirror | concave mirror |
| 27 | sphere | 5743.26 | 34 | SiO2 |  |
| 28 | sphere | 883.05 | 860.5 | air |  |
| 29 | sphere | 528.8 | 60 | CaF2 |  |
| 30 | sphere | -447.01 | 7 | air |  |
| 31 | sphere | -368.84 | 20 | SiO2 |  |
| 32 | sphere | -1406.21 | 1 | air |  |
| 33 | sphere | 256.78 | 50 | CaF2 |  |
| 34 | sphere | 2448.55 | 1 | air |  |
| 35 | sphere | 195.15 | 56 | CaF2 |  |
| 36 | sphere | 738.72 | 5.8 | air |  |
| 37 | sphere | 2843.45 | 20 | SiO2 |  |
| 38 | sphere | 120.29 | 5 | air |  |
| 39 | sphere | 121.81 | 60 | CaF2 |  |
| 40 | sphere | -833.9 | 5 | air |  |
| 41 | sphere | -495.91 | 24 | SiO2 |  |
| 42 | sphere | 2014.55 | 4 | air |  |
| 43 | sphere | 117.12 | 36 | CaF2 |  |
| 44 | sphere | -1170.37 | 4 | air |  |
| 45 | sphere | -2005.41 | 20 | SiO2 |  |
| 46 | sphere | 886.78 | 23.9 | air |  |
| 47 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.508327; CaF2 is calcium fluoride with the index 1.467845. A
mirror sends the light back into the material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.4 |  | 0.004 | printed | text |
| image | paraxial image behind the last surface of the table |  | 23.9 | mm | 0.25 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that the image side is telecentric. With the stop
  at surface 29 the middle rays reach the image nearly straight, so that is the best guess.
- The table of the patent is unfolded: behind each concave mirror the light goes on in the same
  direction, and a row with an infinite radius stands for the mirror. Here the light really turns
  back, so the signs behind a mirror are changed and the extra row is left out.
- The light is folded by two plane mirrors with holes. They stand at the images inside the lens and
  let the light through there. The table does not show this.
- The index of quartz glass at 248 nm is printed in the text.
- For surfaces 33 and 39 the material is missing in the table. Table 4 prints SiO2 for the same
  lenses, and with it the image is right.
- The table has only two decimals for the radii and one for the distances. So the image lies at
  24.00 mm instead of the printed 23.9 mm, and the magnification is 0.2008 instead of 0.2.
- Aperture: the numerical aperture 0.4 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives this object height.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
