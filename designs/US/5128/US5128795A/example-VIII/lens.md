# Laser scanning lens, 1 element, 326.349 mm

- lens: US5128795A/example-VIII
- source: US5128795A
- example: Example VIII, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 326.349
- half_field_deg: 40
- wavelength_um: 0.78
- reading: AI

## Description

A scanning lens of a single element for a laser printer, by Ricoh. The light on the turning mirror
already runs together, so one lens of high index gives a flat picture. The table runs from the
turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the wavelength of the laser, which the patent does not print; 0.78 um is
  assumed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of -160 from surface 1.
- Stop: 70 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 250 | 20 | 1.766 | asphere |
| 2 | infinity | 93.538 | air |  |

Materials are given by their refractive index.

| surface | K | A4 |
|---|---|---|
| 1 | -14 | 4.65E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 326.349 | mm | 1.31 | printed | data of Example VIII, in text.md |
| h | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 40 deg | 111.8 | mm | 1.12 | printed | half of the scanning width of Example VIII, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The light that reaches the turning mirror is not parallel but runs together towards a point 160 mm
  behind the first principal plane of the lens (s in the patent). So the object distance is
  negative: the beam would focus 160 mm behind surface 1 if the lens were not there. When the mirror
  turns, this point moves on a circle around the mirror.
- The table was read by an AI from the text of the patent and traced before it was taken.
