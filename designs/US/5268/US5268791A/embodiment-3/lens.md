# Triplet with one gradient-glass lens, f = 50 mm, embodiment 3

- lens: US5268791A/embodiment-3
- source: US5268791A
- example: Embodiment 3
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.0
- f_number: 2.0
- half_field_deg: 23.35
- wavelength_um: 0.5876
- reading: AI

## Description

A triplet, the simplest well corrected camera lens, for the 35 mm format. One of its outer lenses is
thick and made of gradient glass, which allows a triplet to be as fast as F/2. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.9342 | 8.7694 | 1.77250/49.66 |  |
| 2 | -409.5004 | 7.2432 | air |  |
| 3 | -42.8274 | 1.2 | 1.72151/29.24 |  |
| 4 | 94.5537 | 1.2 | air |  |
| 5 | infinity | 7.3475 | air | stop |
| 6 | -57.1982 | 11.7438 | gradient 1 |  |
| 7 | -174.6559 | 37.50198 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.72 | -1.4647E-03 | 6.4216E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | heading of embodiment 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
