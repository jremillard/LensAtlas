# Lithography lens for 248 nm with two concave mirrors, 5 times smaller, NA 0.45

- lens: US5636066A/table-4
- source: US5636066A
- example: Third embodiment, second example, Table 4, FIG. 19, in text.md
- type: lithography, mirrors and lenses
- elements: 22
- surfaces: sphere, mirror
- materials: fused silica, calcium fluoride, one index each
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.45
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

- Object at a distance of 121.4 from surface 1.
- Stop: not given in the text. Use surface 29. No expected value depends on it.
- Numerical aperture at the object 0.09.
- Field: object heights up to 25.
- Image: surface 47, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 767.44 | 15 | SiO2 |  |
| 2 | sphere | 163.77 | 4 | air |  |
| 3 | sphere | 166.54 | 25 | SiO2 |  |
| 4 | sphere | -505.97 | 0.5 | air |  |
| 5 | sphere | 233.77 | 18 | SiO2 |  |
| 6 | sphere | 149.4 | 6.5 | air |  |
| 7 | sphere | 166.94 | 23.5 | SiO2 |  |
| 8 | sphere | 469.37 | 298.5 | air |  |
| 9 | sphere | 606.7 | 15 | SiO2 |  |
| 10 | sphere | 238.92 | 20 | air |  |
| 11 | sphere | -359.02 | 30 | SiO2 |  |
| 12 | sphere | -210.62 | 100 | air |  |
| 13 | sphere | 3003.74 | 30 | SiO2 |  |
| 14 | sphere | -689.22 | 9.5 | air |  |
| 15 | sphere | -329.44 | 20 | SiO2 |  |
| 16 | sphere | -896.85 | 1.5 | air |  |
| 17 | sphere | 306.66 | 30 | SiO2 |  |
| 18 | sphere | 1333.63 | 447 | air |  |
| 19 | sphere | -414.75 | 17 | SiO2 |  |
| 20 | sphere | -1772.13 | 12 | air |  |
| 21 | sphere | -427.51 | -12 | mirror | concave mirror |
| 22 | sphere | -1772.13 | -17 | SiO2 |  |
| 23 | sphere | -414.75 | -652.6 | air |  |
| 24 | sphere | 440.69 | -17 | SiO2 |  |
| 25 | sphere | 2852.06 | -12 | air |  |
| 26 | sphere | 416.58 | 12 | mirror | concave mirror |
| 27 | sphere | 2852.06 | 17 | SiO2 |  |
| 28 | sphere | 440.69 | 432.6 | air |  |
| 29 | sphere | 289.73 | 30 | CaF2 |  |
| 30 | sphere | -246.7 | 3.5 | air |  |
| 31 | sphere | -193.54 | 10 | SiO2 |  |
| 32 | sphere | -599.6 | 0.5 | air |  |
| 33 | sphere | 144.65 | 20 | CaF2 |  |
| 34 | sphere | 1180.27 | 0.5 | air |  |
| 35 | sphere | 94.98 | 32 | CaF2 |  |
| 36 | sphere | 342.58 | 2.9 | air |  |
| 37 | sphere | 1588.35 | 12 | SiO2 |  |
| 38 | sphere | 61.18 | 3 | air |  |
| 39 | sphere | 60.4 | 27 | CaF2 |  |
| 40 | sphere | -523.49 | 2.5 | air |  |
| 41 | sphere | -217.42 | 12 | SiO2 |  |
| 42 | sphere | -620.7 | 2 | air |  |
| 43 | sphere | 62.05 | 18 | CaF2 |  |
| 44 | sphere | -518.54 | 2 | air |  |
| 45 | sphere | -653.52 | 10 | SiO2 |  |
| 46 | sphere | 600.35 | 12 | air |  |
| 47 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.508327; CaF2 is calcium fluoride with the index 1.467845. A
mirror sends the light back into the material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0035 | printed | text |
| na_image | numerical aperture at the image | axis | 0.45 |  | 0.0045 | printed | text |
| image | paraxial image behind the last surface of the table |  | 12 | mm | 0.25 | printed | last thickness of the table |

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
- The table has only two decimals for the radii and one for the distances. So the image lies at
  12.00 mm instead of the printed 12 mm, and the magnification is 0.2028 instead of 0.2.
- Aperture: the numerical aperture 0.45 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives this object height.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
