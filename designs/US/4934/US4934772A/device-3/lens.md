# Laser scanning lens, 2 elements

- lens: US4934772A/device-3
- source: US4934772A
- example: Device embodiment 3, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 53
- wavelength_um: 0.78
- reading: AI

## Description

A scanning lens of a single element for a laser printer, by Ricoh. The light on the turning mirror
already runs together, so the lens can be thick and simple, and with a glass of high index the
picture stays flat. A long toroidal lens near the drum corrects the field curvature across the scan
line. Toric surfaces give it a different power across the scan line: there it images the mirror
facet onto the drum, so that a tilted facet does no harm. The table runs from the turning mirror to
the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at the wavelength of the laser, which the patent does not print; 0.78 um is
  assumed.

## System

- Object at a distance of -248.889 from surface 1.
- Stop: 44 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 53 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 16 | 1.8 |  |
| 2 | sphere | -128 | 68.81 | air |  |
| 3 | toroid | y: 633, x: 12.5 | 3 | 1.48519 |  |
| 4 | toroid | y: 630, x: infinity | 25.17 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f1 | focal length of element 1 |  | 160 | mm | 1.28 | printed | data of Device embodiment 3, in text.md |
| bf | paraxial image along the scan line, from the last surface |  | 25.17 | mm | 0.101 | printed | data of Device embodiment 3, in text.md |
| h | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 53 deg | 111.35 | mm | 1.11 | printed | half of the write width of Device embodiment 3, in text.md |
| f2_x | focal length of element 2 across the scan line (x) |  | 25.763 | mm | 0.2 | printed | data of Device embodiment 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The light that reaches the turning mirror is not parallel but runs together towards a point 240 mm
  behind the first principal plane of the lens (s in the patent). So the object distance is
  negative: the beam would focus 248.889 mm behind surface 1 if the lens were not there. When the
  mirror turns, this point moves on a circle around the mirror.
- The long lens near the drum is a toroid; the text does not say about which axis the arcs turn.
- The last distance is printed as 28.17 mm. 25.17 mm is taken: then d2, d3 and d4 add up to the same
  length as in the second device embodiment, and the focus and the printed write width fit.
- The first lens is embodiment 7 made 0.8 times as large.
- Across the scan line the image of the turning mirror lies 29.2 mm behind the lens, with a
  magnification of -0.315. The drum is at 25.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
