# Laser scanning lens, 2 elements, 300 mm, f/60

- lens: US4179183A/example-15
- source: US4179183A
- example: Example 15, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 60
- half_field_deg: 21.04
- wavelength_um: 0.6328
- reading: AI

## Description

An f-theta lens for a laser printer, by Canon, made of two lenses. The table runs from the turning
mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The refractive index is that at 632.8 nm, as printed.

## System

- Object at infinity.
- Stop: 134.4845 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.04 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -59.1845 | 3.3766 | 1.65 |  |
| 2 | -68.8766 | 1.3993 | air |  |
| 3 | -429.3281 | 14.6846 | 1.65 |  |
| 4 | -109.7716 | 315.0033 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | data of Example 15, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Check of the scan: at 7.01, 14.03 and 21.04 degrees the beam lands at 36.7, 73.5 and 110.0 mm; the
  focal length times the angle gives 36.7, 73.5 and 110.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
