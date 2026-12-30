# Laser scanning lens, 1 element, 300 mm, f/100

- lens: US4695132A/example-4
- source: US4695132A
- example: Example 4, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 100
- half_field_deg: 21
- wavelength_um: 0.6328
- reading: AI

## Description

An f-theta lens for a laser printer, by Ricoh, made of a single meniscus lens with its hollow side
towards the turning mirror. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the wavelength of the laser. The text gives 632.8 nm (helium-neon laser)
  for its estimates.

## System

- Object at infinity.
- Stop: 106 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1000 | 10 | 1.800 |  |
| 2 | -194.409 | 301.3341 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | data of Example 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Check of the scan: at 7, 14 and 21 degrees the beam lands at 36.7, 73.5 and 110.7 mm; the focal
  length times the angle gives 36.7, 73.3 and 110.0 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
