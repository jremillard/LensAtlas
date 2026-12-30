# Laser scanning lens, 1 element, 200 mm

- lens: US4934772A/embodiment-15
- source: US4934772A
- example: Embodiment 15, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 200
- half_field_deg: 50
- wavelength_um: 0.78
- reading: AI

## Description

A scanning lens of a single element for a laser printer, by Ricoh. The light on the turning mirror
already runs together, so the lens can be thick and simple, and with a glass of high index the
picture stays flat. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the wavelength of the laser, which the patent does not print; 0.78 um is
  assumed.

## System

- Object at a distance of -133.559 from surface 1.
- Stop: 68 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 800 | 30 | 1.8 |  |
| 2 | -196.667 | 71.667 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | data of Embodiment 15, in text.md |
| bf | paraxial image from the last surface |  | 71.667 | mm | 0.287 | printed | data of Embodiment 15, in text.md |
| h | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 50 deg | 116.5 | mm | 1.17 | printed | half of the write width of Embodiment 15, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The light that reaches the turning mirror is not parallel but runs together towards a point 120 mm
  behind the first principal plane of the lens (s in the patent). So the object distance is
  negative: the beam would focus 133.559 mm behind surface 1 if the lens were not there. When the
  mirror turns, this point moves on a circle around the mirror.
- The table was read by an AI from the text of the patent and traced before it was taken.
