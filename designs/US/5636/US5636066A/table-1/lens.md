# Lithography lens for 193 nm with one concave mirror, 4 times smaller, NA 0.4

- lens: US5636066A/table-1
- source: US5636066A
- example: First embodiment, Table 1, FIG. 6, in text.md
- type: lithography, mirrors and lenses
- elements: 20
- surfaces: sphere, mirror
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.4
- wavelength_um: 0.193
- reading: AI

## Description

A lens with mirrors for making chips, by Nikon. One concave mirror and 19 lenses of quartz glass.
The light makes an image on the way, just where a plane mirror has a small hole. It goes through the
hole once and is turned aside by the mirror the other time, so no beam splitter is needed.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 193 nm, the wavelength of the patent: SiO2 1.561.

## System

- Object at a distance of 2.2 from surface 1.
- Stop: not given in the text. Use surface 22. No expected value depends on it.
- Numerical aperture at the object 0.1.
- Field: object heights up to 20.
- Image: surface 42, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 35.81 | 8 | SiO2 |  |
| 2 | sphere | 59.46 | 12.6 | air |  |
| 3 | sphere | 356.73 | 6 | SiO2 |  |
| 4 | sphere | 30.2 | 11.7 | air |  |
| 5 | sphere | 41.51 | 8 | SiO2 |  |
| 6 | sphere | -300.87 | 7.3 | air |  |
| 7 | sphere | -79.79 | 6 | SiO2 |  |
| 8 | sphere | 50.6 | 221.9 | air |  |
| 9 | sphere | -110.93 | 10 | SiO2 |  |
| 10 | sphere | -226.62 | 6 | air |  |
| 11 | sphere | -126.76 | -6 | mirror | concave mirror |
| 12 | sphere | -226.62 | -10 | SiO2 |  |
| 13 | sphere | -110.93 | -119.9 | air |  |
| 14 | sphere | 31.41 | -8 | SiO2 |  |
| 15 | sphere | 28.37 | -1 | air |  |
| 16 | sphere | 76.17 | -6 | SiO2 |  |
| 17 | sphere | 38.1 | -1 | air |  |
| 18 | sphere | -130.38 | -8 | SiO2 |  |
| 19 | sphere | 122.63 | -1 | air |  |
| 20 | sphere | -76.08 | -9.4 | SiO2 |  |
| 21 | sphere | -61.43 | -34.9 | air |  |
| 22 | sphere | -172.92 | -8 | SiO2 |  |
| 23 | sphere | 139.74 | -1 | air |  |
| 24 | sphere | -148.11 | -8 | SiO2 |  |
| 25 | sphere | 277.55 | -2.6 | air |  |
| 26 | sphere | 68.13 | -7.5 | SiO2 |  |
| 27 | sphere | 144.78 | -0.3 | air |  |
| 28 | sphere | -111.88 | -11 | SiO2 |  |
| 29 | sphere | 244.49 | -0.5 | air |  |
| 30 | sphere | -78.03 | -11 | SiO2 |  |
| 31 | sphere | -335.3 | -5 | air |  |
| 32 | sphere | 89.48 | -9 | SiO2 |  |
| 33 | sphere | 178.22 | -3 | air |  |
| 34 | sphere | -61.88 | -8 | SiO2 |  |
| 35 | sphere | 734.75 | -5 | air |  |
| 36 | sphere | -47.13 | -6 | SiO2 |  |
| 37 | sphere | -22.27 | -2 | air |  |
| 38 | sphere | -26.01 | -8.5 | SiO2 |  |
| 39 | sphere | -208.27 | -3 | air |  |
| 40 | sphere | -18.76 | -5 | SiO2 |  |
| 41 | sphere | -15.39 | -11.9 | air |  |
| 42 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.561. A mirror sends the light back into the material in front
of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.4 |  | 0.004 | printed | text |
| image | paraxial image behind the last surface of the table |  | -11.9 | mm | 0.25 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that the image side is telecentric. With the stop
  at surface 22 the middle rays reach the image nearly straight, so that is the best guess.
- The table of the patent is unfolded: behind each concave mirror the light goes on in the same
  direction, and a row with an infinite radius stands for the mirror. Here the light really turns
  back, so the signs behind a mirror are changed and the extra row is left out.
- The light is folded by a plane mirror with a hole. It stands at the image inside the lens and lets
  the light through there. The table does not show this.
- The index of quartz glass at 193 nm is printed in the text.
- The table has only two decimals for the radii and one for the distances. So the image lies at
  12.03 mm instead of the printed 11.9 mm.
- Aperture: the numerical aperture 0.4 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives this object height.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.08 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
