# Infrared fisheye lens that sees 270 degrees, f/1, 3.5 to 5 um

- lens: US5502592A/table-ii
- source: US5502592A
- example: Table II, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 4.0
- reading: AI

## Description

A lens for thermal cameras that sees much more than a half sphere: 270 degrees, so it even looks
backward. The image grows almost evenly with the angle. Four silicon lenses for 3.5 to 5 um, one
surface is a conic.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent names only the material. The refractive index is from the literature: silicon 3.42530
  at 4 um.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number 1 (printed).
- Half field: 135 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.502 | 1.376 | 3.42530 | silicon |
| 2 | 29.981 | 74.757 | air |  |
| 3 | -37.647 | 1.651 | 3.42530 | silicon, asphere |
| 4 | -46.232 | 20.952 | air |  |
| 5 | -53.021 | 1.926 | 3.42530 | silicon |
| 6 | -35.011 | 0.055 | air |  |
| 7 | 21.091 | 1.926 | 3.42530 | silicon |
| 8 | 30.014 | 3.963 | air |  |
| 9 | infinity | 13.999 | air | stop |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 3 | 4.856 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance | behind the stop | 13.999 | mm | 0.05 | printed | last distance of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is not printed; 3.59 mm is calculated from the table.
- The stop stands behind the lenses, in the light that goes to the image.
- Rays at 135 degrees come from behind the front lens. A ray trace must start them on the front
  surface and not on a plane in front of it.
- The printed conic constant is K: on the axis the light of the full opening meets within 0.4 waves
  or better; with K - 1 it is several times worse.
- The table was read by an AI from the text of the patent and traced before it was taken.
