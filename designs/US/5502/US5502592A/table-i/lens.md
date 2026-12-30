# Infrared fisheye lens that sees 270 degrees, f/1, 8 to 12 um

- lens: US5502592A/table-i
- source: US5502592A
- example: Table I, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 10.0
- reading: AI

## Description

A lens for thermal cameras that sees much more than a half sphere: 270 degrees, so it even looks
backward. The image grows almost evenly with the angle. Four germanium lenses, one surface is a
conic.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent names only the material. The refractive index is from the literature: germanium 4.00431
  at 10 um.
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
| 1 | 42.777 | 1.305 | 4.00431 | germanium |
| 2 | 25.969 | 63.514 | air |  |
| 3 | -34.17 | 1.566 | 4.00431 | germanium, asphere |
| 4 | -41.214 | 21.08 | air |  |
| 5 | -48.139 | 1.827 | 4.00431 | germanium |
| 6 | -36.454 | 0.052 | air |  |
| 7 | 24.532 | 1.827 | 4.00431 | germanium |
| 8 | 35.388 | 3.654 | air |  |
| 9 | infinity | 15.249 | air | stop |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 3 | 3.326 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance | behind the stop | 15.249 | mm | 0.05 | printed | last distance of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is not printed; 3.41 mm is calculated from the table.
- The stop stands behind the lenses, in the light that goes to the image.
- Rays at 135 degrees come from behind the front lens. A ray trace must start them on the front
  surface and not on a plane in front of it.
- The printed conic constant is K: on the axis the light of the full opening meets within 0.4 waves
  or better; with K - 1 it is several times worse.
- The text gives an image of 12.8 mm diameter.
- The table was read by an AI from the text of the patent and traced before it was taken.
