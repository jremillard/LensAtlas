# Three element objective with plastic aspheres, 12 mm F/1.4, example II

- lens: US3944337A/example-ii
- source: US3944337A
- example: Example II, in text.md
- type: photographic objective
- elements: 3
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.0
- f_number: 1.4
- half_field_deg: 16.61
- wavelength_um: 0.5876
- reading: AI

## Description

A lens of only three elements for a small camera or projector, by Eastman Kodak, among the first
with plastic aspheric lenses. The first two are plastic (acrylic and polystyrene), the last is glass
and looks the same from both sides, so that it cannot be put in the wrong way round. It is a little
faster than Example I.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints curvatures of the aspheric surfaces, here changed to radii.

## System

- Object at infinity.
- Stop: 1.8 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.61 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.381212 | 3.7 | 1.49168/57.4 | asphere |
| 2 | -14.13758 | 0.825 | air | asphere |
| 3 | -12.11823 | 0.8 | 1.59028/30.9 | asphere |
| 4 | 4.291187 | 1.123 | air | asphere |
| 5 | 9.4018 | 2.697 | 1.734/51.0 |  |
| 6 | -9.4018 | 7.994872 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -0.81198436 |
| 2 | -20.27948769 |
| 3 | -1 |
| 4 | -1 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12 | mm | 0.048 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent prints S_1 = 1.800 in front of the first lens and says that D in the drawing is a
  diaphragm. S_1 is taken as the distance from this diaphragm to surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
