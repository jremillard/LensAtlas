# Laser scanning lens, 2 cylindrical elements, 300 mm

- lens: US4318583A/example-30
- source: US4318583A
- example: Example 30, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- half_field_deg: 25.78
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
- Stop: 43.8845 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 25.78 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 171.3399, x: infinity | 6.3061 | 1.78002 |  |
| 2 | toroid | y: -290.1454, x: infinity | 9.6543 | air |  |
| 3 | toroid | y: 275.0705, x: infinity | 8.0766 | 1.5104 |  |
| 4 | toroid | y: 79.5611, x: infinity | 260.0502 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 300 | mm | 1.2 | printed | data of Example 30, in text.md |
| f1 | focal length of element 1 (300 mm divided by its printed power φ1) |  | 138.93 | mm | 0.56 | printed | data of Example 30, in text.md |
| f2 | focal length of element 2 (300 mm divided by its printed power φ2) |  | -222.42 | mm | 0.89 | printed | data of Example 30, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Signs: the patent prints r2 = 290.1454. Here r2 has the opposite sign. Only then is the focal
  length 300 mm and do the powers of the two elements (φ1, φ2) come out as printed.
- For a mirror that swings like a pendulum, with an amplitude of 20 degrees: the spot moves with
  constant speed although the mirror slows down towards the ends. So the picture height is not
  proportional to the angle.
- The patent does not print the focal length of this example. 300 mm, as in Examples 1 to 15, agrees
  with the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
