# Triplet with one gradient-glass lens, f = 50 mm, embodiment 2

- lens: US5268791A/embodiment-2
- source: US5268791A
- example: Embodiment 2
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.0
- f_number: 1.8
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
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.9272 | 12.562 | gradient 1 |  |
| 2 | 32.5593 | 5.0309 | air |  |
| 3 | infinity | 1.8789 | air | stop |
| 4 | -102.8976 | 1.1898 | 1.80518/25.43 |  |
| 5 | 30.1704 | 4.3536 | air |  |
| 6 | 71.3046 | 4.5307 | 1.81600/46.62 |  |
| 7 | -34.9252 | 34.41273 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.713 | -1.2E-03 | 5.0812E-07 | 2.9369E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | heading of embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
