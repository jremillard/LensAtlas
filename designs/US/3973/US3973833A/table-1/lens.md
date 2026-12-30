# Laser scanning lens, 2 elements, 250 mm, f/5

- lens: US3973833A/table-1
- source: US3973833A
- example: Table I in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 250
- f_number: 5
- wavelength_um: 0.5876
- reading: AI

## Description

A laser scanning lens by Zygo Corporation from the patent "Lens where the light rays obey the
relation H=KF.theta.". It has 2 elements with spherical surfaces only. The focal length is 250 mm at
f/5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 248.87 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 482.404 | 14 | 1.648 / 33.85 | element 1 |
| 2 | -89.301 | 7.76 | air |  |
| 3 | -82.404 | 6.6 | 1.762 / 26.53 | element 2 |
| 4 | -174.752 | 230.1129 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 250 | mm | 0.8 | printed | Table I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror of the scanner. The patent puts it at the front focal point, so
  that the beams leave the lens parallel to the axis. The distance is calculated.
- The lens is meant for a helium-neon laser (632.8 nm). The printed indices are for the d line; with
  them the focal length is 249.4 mm, with those of the same glasses for the laser it is 250.8 mm.
- Parallel light from the other side comes together sharply at this point (within 0.07 mm at f/5):
  that is how the lens is used.
- Claim 2 prints the table again with the same numbers.
- The table was read by an AI from the text of the patent and traced before it was taken.
