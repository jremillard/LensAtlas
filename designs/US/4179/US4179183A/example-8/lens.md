# Laser scanning lens, 2 elements, 300 mm, f/60

- lens: US4179183A/example-8
- source: US4179183A
- example: Example 8, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 60
- half_field_deg: 21.12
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
- Stop: 15.7232 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.12 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -189.4439 | 4.1992 | 1.65 |  |
| 2 | -857.7339 | 51.0926 | air |  |
| 3 | 1803.8304 | 9.9685 | 1.65 |  |
| 4 | -134.7829 | 347.5789 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | data of Example 8, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Check of the scan: at 7.04, 14.08 and 21.12 degrees the beam lands at 36.8, 73.6 and 110.0 mm; the
  focal length times the angle gives 36.9, 73.7 and 110.6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
