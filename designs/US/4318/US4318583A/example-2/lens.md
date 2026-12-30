# Laser scanning lens, 2 cylindrical elements, 300 mm, f/60

- lens: US4318583A/example-2
- source: US4318583A
- example: Example 2, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 60
- half_field_deg: 20.8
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
- Stop: 13.571 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.8 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -204.873, x: infinity | 2.82 | 1.65 |  |
| 2 | toroid | y: 39.111, x: infinity | 3.088 | air |  |
| 3 | toroid | y: 53.927, x: infinity | 4.195 | 1.65 |  |
| 4 | toroid | y: -68.043, x: infinity | 324.9277 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 300 | mm | 1.2 | printed | data of Example 2, in text.md |
| f1 | focal length of element 1 (300 mm divided by its printed power φ1) |  | -50.37 | mm | 0.2 | printed | data of Example 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The spot moves with constant speed when the mirror turns with constant speed.
- Check of the scan: at 6.93, 13.87 and 20.8 degrees the beam lands at 36.3, 73.0 and 109.9 mm; the
  focal length times the angle gives 36.2, 72.5 and 108.8 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
