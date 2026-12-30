# Laser scanning lens, 2 elements

- lens: US4934772A/device-9
- source: US4934772A
- example: Device embodiment 9, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 52
- wavelength_um: 0.78
- reading: AI

## Description

A scanning lens for a laser printer, by Ricoh. The light on the turning mirror already runs
together, so the lens can be thick and simple. A long toroidal lens near the drum corrects the field
curvature across the scan line. Toric surfaces give it a different power across the scan line: there
it images the mirror facet onto the drum, so that a tilted facet does no harm. The table runs from
the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at the wavelength of the laser, which the patent does not print; 0.78 um is
  assumed.

## System

- Object at a distance of -145.926 from surface 1.
- Stop: 36 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 52 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 22 | 1.51118 |  |
| 2 | sphere | -102.236 | 38 | air |  |
| 3 | toroid | y: 220, x: 12.5 | 3 | 1.4 |  |
| 4 | toroid | y: 227, x: infinity | 38.737 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f1 | focal length of element 1 |  | 200 | mm | 1.6 | printed | data of Device embodiment 9, in text.md |
| bf | paraxial image along the scan line, from the last surface |  | 38.737 | mm | 0.155 | printed | data of Device embodiment 9, in text.md |
| h | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 52 deg | 108.3 | mm | 1.08 | printed | half of the write width of Device embodiment 9, in text.md |
| f2_y | focal length of element 2 along the scan line (y) |  | 15980 | mm | 64 | printed | data of Device embodiment 9, in text.md |
| f2_x | focal length of element 2 across the scan line (x) |  | 31.25 | mm | 0.25 | printed | data of Device embodiment 9, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The light that reaches the turning mirror is not parallel but runs together towards a point
  181.926 mm behind the mirror, as printed. So the object distance is negative: the beam would focus
  145.926 mm behind surface 1 if the lenses were not there. When the mirror turns, this point moves
  on a circle around the mirror.
- In the patent X is the direction of the scan and Y the one across. Here y is along the scan line,
  as in all lenses of this collection.
- The long lens near the drum is a toroid; the text does not say about which axis the arcs turn.
- `f2_y`: the patent prints 15980 mm, but its radii give 15890 mm. Probably two digits are
  exchanged.
- Across the scan line the image of the turning mirror lies 42.2 mm behind the lens, with a
  magnification of -0.562. The drum is at 38.7 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
