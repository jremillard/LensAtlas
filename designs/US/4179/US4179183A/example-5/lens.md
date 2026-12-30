# Laser scanning lens, 2 elements, 300 mm, f/60

- lens: US4179183A/example-5
- source: US4179183A
- example: Example 5, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 60
- half_field_deg: 19.1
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
- Stop: 115.584 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 783.755 | 6.2 | 1.65 |  |
| 2 | 114.433 | 1.743 | air |  |
| 3 | 121.627 | 16.059 | 1.65 |  |
| 4 | -232.64 | 299.992 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | data of Example 5, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens.
  The light goes straight on here, without the fold, and the scan angle is the field angle. The
  text prints this distance as "do" instead of "d0".
- Check of the scan: at 6.37, 12.73 and 19.1 degrees the beam lands at 33.4, 66.8 and 100.0 mm;
  the focal length times the angle gives 33.4, 66.7 and 100.0 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
