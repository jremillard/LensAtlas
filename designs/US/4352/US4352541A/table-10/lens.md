# Laser scanning lens for a point source, 1 element

- lens: US4352541A/table-10
- source: US4352541A
- example: Table 10, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 15
- wavelength_um: 0.6328
- reading: AI

## Description

A scanning lens of a single element for a laser printer, by Canon. The light on the turning mirror
comes from a point (a laser diode) and is not parallel. It is for a mirror that swings like a
pendulum with an amplitude of 27.5 degrees. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 632.8 nm, the wavelength of the helium-neon laser in the text.

## System

- Object at a distance of 300 from surface 1.
- Stop: 22.5 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -73.89551 | 5 | 1.8 |  |
| 2 | -47.10851 | 297.7539 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface |  | 300 | mm | 5.6 | printed | g' = 300 mm in text.md, with the printed depth of focus of 5.6 mm as tolerance |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent does not print a focal length for this table; it calculates with 300 mm from the light
  source to the lens and about 300 mm from the lens to the drum. The focal length is 150.0 mm,
  calculated.
- The half field of 15 degrees is the angle for which the text estimates the depth of focus.
- The same lens is Example 43 of US4318583A, there as a cylindrical lens.
- Left out: 149 thin lenses without thickness (Tables 1 to 9), scaled to a focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
