# Lithography lens for 193 nm with three concave mirrors, same size, NA 0.45

- lens: US5636066A/table-5
- source: US5636066A
- example: Fourth embodiment, first example, Table 5, FIG. 26, in text.md
- type: lithography, mirrors and lenses
- elements: 12
- surfaces: sphere, mirror
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: -1.0
- numerical_aperture: 0.45
- wavelength_um: 0.193
- reading: AI

## Description

A lens with mirrors for making chips, by Nikon. Three concave mirrors and 9 lenses of quartz glass.
The light makes an image on the way, just where a plane mirror has a small hole. It goes through the
hole once and is turned aside by the mirror the other time, so no beam splitter is needed.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 193 nm, the wavelength of the patent: SiO2 1.561.

## System

- Object at a distance of 15.5 from surface 1.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Numerical aperture at the object 0.45.
- Field: image heights up to 10.
- Image: surface 24, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 125.97 | 18.5 | SiO2 |  |
| 2 | sphere | 138.88 | 1 | air |  |
| 3 | sphere | 425.68 | 19 | SiO2 |  |
| 4 | sphere | -190.98 | 7 | air |  |
| 5 | sphere | -69.1 | 7 | SiO2 |  |
| 6 | sphere | -55.19 | 0.1 | air |  |
| 7 | sphere | 310.82 | 31 | SiO2 |  |
| 8 | sphere | 327.82 | 1188 | air |  |
| 9 | sphere | -1189.91 | -1148.7 | mirror | concave mirror |
| 10 | sphere | 206.41 | -53 | SiO2 |  |
| 11 | sphere | 137.56 | -191 | air |  |
| 12 | sphere | 277.08 | 191 | mirror | concave mirror |
| 13 | sphere | 137.56 | 53 | SiO2 |  |
| 14 | sphere | 206.41 | 1148.7 | air |  |
| 15 | sphere | -1189.91 | -1188 | mirror | concave mirror |
| 16 | sphere | 327.82 | -31 | SiO2 |  |
| 17 | sphere | 310.82 | -0.1 | air |  |
| 18 | sphere | -55.19 | -7 | SiO2 |  |
| 19 | sphere | -69.1 | -7 | air |  |
| 20 | sphere | -190.98 | -19 | SiO2 |  |
| 21 | sphere | 425.68 | -1 | air |  |
| 22 | sphere | 138.88 | -18.5 | SiO2 |  |
| 23 | sphere | 125.97 | -15.4 | air |  |
| 24 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.561. A mirror sends the light back into the material in front
of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 1 |  | 0.004 | printed | text |
| na_image | numerical aperture at the image | axis | 0.45 |  | 0.0045 | printed | text |
| image | paraxial image behind the last surface of the table |  | -15.4 | mm | 0.25 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that the image side is telecentric. With the stop
  at surface 12 the middle rays reach the image nearly straight, so that is the best guess.
- The table of the patent is unfolded: behind each concave mirror the light goes on in the same
  direction, and a row with an infinite radius stands for the mirror. Here the light really turns
  back, so the signs behind a mirror are changed and the extra row is left out.
- The light is folded by two plane mirrors with holes. They stand at the images inside the lens and
  let the light through there. The table does not show this.
- The index of quartz glass at 193 nm is printed in the text.
- Correction: the distances behind surface 12 and behind the second concave mirror are printed as
  1191.0. With 191.0 the image is right and has the same size as the object; with the printed number
  the light misses the mirror.
- The material is missing for the lens in front of surface 206.41 on the way back. It is the same as
  on the way there.
- The table has only two decimals for the radii and one for the distances. So the image lies at
  15.60 mm instead of the printed 15.4 mm.
- Aperture: the numerical aperture 0.45 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives this image height.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.4 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
