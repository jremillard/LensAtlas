# Single-lens camera objective, 35 mm F/13.5 with a meniscus graded along the axis, embodiment 1

- lens: US4930880A/embodiment-1
- source: US4930880A
- example: Embodiment 1
- type: camera lens
- elements: 1
- surfaces: sphere
- materials: radial gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 35.0
- f_number: 13.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens made of one plastic meniscus, with the stop behind it. The index and the dispersion of
one meniscus change along the axis, so that this single lens corrects its own color error. From
Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index of the gradients with the columns term and value: n(r, z) = sum of N_ij r^i z^j. The term
  N20 is the coefficient of r², N01 the one of z. r is the distance from the axis, z is measured
  from the vertex of the surface where the glass begins, positive to the right.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.1631 | 1.8493 | gradient 1 |  |
| 2 | 8.4369 | 3.1281 | air |  |
| 3 | infinity | 28.40746 | air | stop |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.49216 |
| 1 | 0.5876 | N01 | -4.818E-04 |
| 1 | 0.5876 | N02 | -3.17E-03 |
| 1 | 0.4861 | N00 | 1.49813 |
| 1 | 0.4861 | N01 | -7.639E-04 |
| 1 | 0.4861 | N02 | -1.957E-03 |
| 1 | 0.6563 | N00 | 1.48957 |
| 1 | 0.6563 | N01 | -3.592E-04 |
| 1 | 0.6563 | N02 | -3.696E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.5 | printed | heading of embodiment 1 (tolerance: the rounding of the printed value) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index changes along the axis. Lengths along the axis count from the front vertex of the
  gradient lens, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
