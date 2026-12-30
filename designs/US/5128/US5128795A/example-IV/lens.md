# Laser scanning lens, 2 elements

- lens: US5128795A/example-IV
- source: US5128795A
- example: Example IV, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 40
- wavelength_um: 0.78
- reading: AI

## Description

A scanning lens of a single element for a laser printer, by Ricoh. The light on the turning mirror
already runs together, so one lens of high index gives a flat picture. A long cylindrical lens near
the drum focuses the direction across the scan line. Toric surfaces give it a different power across
the scan line: there it images the mirror facet onto the drum, so that a tilted facet does no harm.
The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at the wavelength of the laser, which the patent does not print; 0.78 um is
  assumed.

## System

- Object at a distance of -160 from surface 1.
- Stop: 70 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 40 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 250 | 20 | 1.766 |  |
| 2 | sphere | infinity | 67 | air |  |
| 3 | toroid | y: infinity, x: 12 | 3 | 1.485 |  |
| 4 | sphere | infinity | 24.518 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f1 | focal length of element 1 |  | 326.349 | mm | 1.31 | printed | data of Example IV, in text.md |
| h | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 40 deg | 108.55 | mm | 1.09 | printed | half of the scanning width of Example IV, in text.md |
| f2_x | focal length of element 2 across the scan line (x) |  | 24.742 | mm | 0.099 | printed | data of Example IV, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The light that reaches the turning mirror is not parallel but runs together towards a point 160 mm
  behind the first principal plane of the lens (s in the patent). So the object distance is
  negative: the beam would focus 160 mm behind surface 1 if the lens were not there. When the mirror
  turns, this point moves on a circle around the mirror.
- The lens near the mirror is that of Example I.
- Across the scan line the image of the turning mirror lies 27.0 mm behind the lens, with a
  magnification of -0.221. The drum is at 24.5 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
