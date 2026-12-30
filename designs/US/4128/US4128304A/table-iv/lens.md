# Abbe microscope condenser of two cemented pairs, 10.5 mm, one aspheric surface

- lens: US4128304A/table-iv
- source: US4128304A
- example: Table IV, in text.md
- type: microscope condenser
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope condenser that keeps the simple form of the Abbe condenser, but with two cemented pairs
in place of two single lenses. By American Optical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 18.9.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.04 | air | aperture stop, front pupil |
| 2 | 12.727 | 10.826 | 1.523 / 58.6 | asphere |
| 3 | -15.135 | 2 | 1.786 / 25.5 |  |
| 4 | -35.151 | 0.1 | air |  |
| 5 | 8.107 | 4.477 | 1.62 / 60.3 |  |
| 6 | infinity | 5.473 | 1.786 / 25.5 |  |
| 7 | infinity | 0.4 | air |  |
| 8 | infinity | 1.25 | 1.5244 / 58.3 | slide |
| 9 | infinity | 0.0003606127 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.536389 | 3.80331E-06 | -4.28527E-08 | 1.24135E-09 | -7.09653E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.5 | mm | 0.03 | printed | Table IV and text (X) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light comes from the lamp side and is focused on the object on the slide. The first surface is
  the front pupil, where the aperture diaphragm of the microscope stands.
- The numerical aperture is printed as "approximately 0.90" for the first condenser of this patent,
  and not separately for this one.
- The aspheric terms stand in the text beside the table: Table III.
- The pupil diameter is twice the focal length times 0.90.
- The table was read by an AI from the text of the patent and traced before it was taken.
