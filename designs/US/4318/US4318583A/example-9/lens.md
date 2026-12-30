# Laser scanning lens, 2 cylindrical elements, 300 mm, f/60

- lens: US4318583A/example-9
- source: US4318583A
- example: Example 9, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 60
- half_field_deg: 20.94
- wavelength_um: 0.6328
- reading: AI

## Description

Two cylindrical lenses that bend the beam only along the scan line, for a laser printer by Canon.
Another cylindrical lens near the drum, without numbers in the patent, focuses the other direction.
The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at 632.8 nm, the wavelength of the helium-neon laser.

## System

- Object at infinity.
- Stop: 72.4612 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.94 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -564.7932, x: infinity | 5.1875 | 1.65 |  |
| 2 | toroid | y: 132.5783, x: infinity | 38.7119 | air |  |
| 3 | toroid | y: 1546.3578, x: infinity | 36.0255 | 1.65 |  |
| 4 | toroid | y: -99.4955, x: infinity | 407.9819 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 300 | mm | 1.2 | printed | data of Example 9, in text.md |
| f1 | focal length of element 1 (300 mm divided by its printed power φ1) |  | -164.7 | mm | 0.66 | printed | data of Example 9, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The spot moves with constant speed when the mirror turns with constant speed.
- Check of the scan: at 6.98, 13.96 and 20.94 degrees the beam lands at 36.6, 73.4 and 110.0 mm; the
  focal length times the angle gives 36.5, 73.1 and 109.6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
