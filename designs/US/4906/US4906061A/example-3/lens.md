# Laser scanning lens, 1 element, 295 mm

- lens: US4906061A/example-3
- source: US4906061A
- example: Example 3, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 295
- half_field_deg: 21
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Ricoh, made of a single lens. A small, fast movement of the
collimator lens (or of the laser) keeps the spot in focus over the whole line, so the lens itself
may have a curved picture. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the wavelength of the laser, which the patent does not print; 0.78 um is
  assumed.

## System

- Object at infinity.
- Stop: 139.999 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 21 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1000 | 10 | 1.9 |  |
| 2 | -210.792 | 296.3969 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 295 | mm | 1.18 | printed | data of Example 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent prints the distance from the front focal point of the lens to the mirror, L1 = 148.371
  mm. The front focal point is 288.37 mm in front of surface 1, so the mirror is 140.00 mm in front
  of it.
- Examples 3 and 7 of the patent have the same lens. In example 3 the collimator lens moves, in
  example 7 the laser.
- Field curvature: the patent prints that at 21 degrees the light comes to a focus 10.1 mm in front
  of the drum if nothing moves.
- Check of the scan: at 7, 14 and 21 degrees the beam lands at 36.1, 72.2 and 108.4 mm; the focal
  length times the angle gives 36.0, 72.1 and 108.1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
