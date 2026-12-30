# Laser scanning lens, 2 cylindrical elements, 300 mm

- lens: US4318583A/example-18
- source: US4318583A
- example: Example 18, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- half_field_deg: 19.54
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
- Stop: 45.1773 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 19.54 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -80.5068, x: infinity | 2.023 | 1.77764 |  |
| 2 | toroid | y: -598.2344, x: infinity | 3.6669 | air |  |
| 3 | toroid | y: -65.978, x: infinity | 3.8509 | 1.78239 |  |
| 4 | toroid | y: -35.3681, x: infinity | 325.8356 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 300 | mm | 1.2 | printed | data of Example 18, in text.md |
| f1 | focal length of element 1 (300 mm divided by its printed power φ1) |  | -119.85 | mm | 0.48 | printed | data of Example 18, in text.md |
| f2 | focal length of element 2 (300 mm divided by its printed power φ2) |  | 92.35 | mm | 0.37 | printed | data of Example 18, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- For a mirror that swings like a pendulum, with an amplitude of 15 degrees: the spot moves with
  constant speed although the mirror slows down towards the ends. So the picture height is not
  proportional to the angle.
- The patent does not print the focal length of this example. 300 mm, as in Examples 1 to 15, agrees
  with the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
