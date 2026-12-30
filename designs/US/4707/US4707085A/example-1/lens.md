# Laser scanning lens for a very wide angle, 2 elements, 100 mm

- lens: US4707085A/example-1
- source: US4707085A
- example: Example 1, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- half_field_deg: 53
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Ricoh, made of two lenses. The table runs from the turning
mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive indices are as printed, taken to be those at 780 nm.

## System

- Object at infinity.
- Stop: 21.62 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 53 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -154.625 | 10.31 | 1.51118 |  |
| 2 | -91.854 | 2.58 | air |  |
| 3 | -302.756 | 14.17 | 1.76605 |  |
| 4 | -76.545 | 101.7906 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | data of Example 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- All lengths are scaled by the patent to a focal length of 100. mm are used here.
- Check of the scan: at 17.67, 35.33 and 53 degrees the beam lands at 30.9, 62.0 and 92.6 mm; the
  focal length times the angle gives 30.8, 61.7 and 92.5 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
