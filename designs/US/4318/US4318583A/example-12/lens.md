# Laser scanning lens, 2 cylindrical elements, 300 mm, f/60

- lens: US4318583A/example-12
- source: US4318583A
- example: Example 12, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 60
- half_field_deg: 28.65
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
- Stop: 51.8253 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.65 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -31.5784, x: infinity | 2.6978 | 1.81236 |  |
| 2 | toroid | y: -41.1848, x: infinity | 1.6902 | air |  |
| 3 | toroid | y: -157.2545, x: infinity | 10.5417 | 1.81236 |  |
| 4 | toroid | y: -64.4092, x: infinity | 332.6433 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 300 | mm | 1.2 | printed | data of Example 12, in text.md |
| f1 | focal length of element 1 (300 mm divided by its printed power φ1) |  | -190.71 | mm | 0.76 | printed | data of Example 12, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Signs: the patent prints r3 = 157.2545. Here r3 has the opposite sign. Only then is the focal
  length 300 mm and do the powers of the two elements (φ1) come out as printed.
- The spot moves with constant speed when the mirror turns with constant speed.
- Check of the scan: at 9.55, 19.1 and 28.65 degrees the beam lands at 50.0, 100.3 and 150.8 mm; the
  focal length times the angle gives 50.0, 100.0 and 150.0 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
