# Laser scanning lens, 2 elements, 300 mm, f/60

- lens: US4179183A/example-1
- source: US4179183A
- example: Example 1, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 60
- half_field_deg: 20.9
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
- Stop: 12.864 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.489 | 0.831 | 1.65 |  |
| 2 | 22.977 | 8.524 | air |  |
| 3 | 47.964 | 9.297 | 1.65 |  |
| 4 | 156.223 | 301.0955 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | data of Example 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Check of the scan: at 6.97, 13.93 and 20.9 degrees the beam lands at 36.5, 73.3 and 110.1 mm; the
  focal length times the angle gives 36.5, 72.9 and 109.4 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
