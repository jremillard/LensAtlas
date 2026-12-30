# Laser scanning lens, 1 element, 430.157 mm

- lens: US5128795A/example-II
- source: US5128795A
- example: Example II, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 430.157
- half_field_deg: 42.5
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

## System

- Object at a distance of -100 from surface 1.
- Stop: 70 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 250 | 20 | 1.766 |  |
| 2 | 1000 | 66.65 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 430.157 | mm | 1.72 | printed | data of Example II, in text.md |
| h | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 42.5 deg | 108.55 | mm | 1.09 | printed | half of the scanning width of Example II, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The light that reaches the turning mirror is not parallel but runs together towards a point
  103.732 mm behind the first principal plane of the lens (s in the patent). So the object distance
  is negative: the beam would focus 100 mm behind surface 1 if the lens were not there. When the
  mirror turns, this point moves on a circle around the mirror.
- The table was read by an AI from the text of the patent and traced before it was taken.
