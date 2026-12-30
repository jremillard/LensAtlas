# Infrared fisheye lens that sees 270 degrees, f/1, 8 to 12 um

- lens: US5502592A/table-v
- source: US5502592A
- example: Table V, in text.md
- type: infrared lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 10.0
- reading: AI

## Description

A lens for thermal cameras that sees much more than a half sphere: 270 degrees, so it even looks
backward. The image grows almost evenly with the angle. Five germanium lenses, all surfaces are
spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent names only the material. The refractive index is from the literature: germanium 4.00431
  at 10 um.

## System

- Object at infinity.
- Stop: surface 11.
- F-number 1 (printed).
- Half field: 135 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.513 | 1.403 | 4.00431 | germanium |
| 2 | 28.536 | 73.303 | air |  |
| 3 | 247.086 | 1.684 | 4.00431 | germanium |
| 4 | -333.311 | 2.987 | air |  |
| 5 | -25.535 | 1.684 | 4.00431 | germanium |
| 6 | -36.016 | 23.728 | air |  |
| 7 | -1269.995 | 1.964 | 4.00431 | germanium |
| 8 | -100.611 | 0.056 | air |  |
| 9 | 21.206 | 1.964 | 4.00431 | germanium |
| 10 | 25.32 | 3.384 | air |  |
| 11 | infinity | 16.286 | air | stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance | behind the stop | 16.286 | mm | 0.05 | printed | last distance of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is not printed; 3.66 mm is calculated from the table.
- The stop stands behind the lenses, in the light that goes to the image.
- Rays at 135 degrees come from behind the front lens. A ray trace must start them on the front
  surface and not on a plane in front of it.
- The table was read by an AI from the text of the patent and traced before it was taken.
