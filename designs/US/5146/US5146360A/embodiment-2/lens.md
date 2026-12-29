# Laser scanning lens with toric surface, 380 mm F/50, embodiment 2

- lens: US5146360A/embodiment-2
- source: US5146360A
- example: Embodiment 2, Table 3, in text.md
- type: laser scanning lens
- elements: 5
- surfaces: sphere, cylinder, toroid
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 380.0
- f_number: 50
- half_field_deg: 27
- wavelength_um: 0.83
- reading: AI

## Description

An f-theta lens for a laser printer, by Minolta. A turning mirror sends a laser beam through it, and
the lens draws a straight line on the drum. Two surfaces have different radii in the scanning
direction and across it, so that small tilts of the mirror do not move the line.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 830 nm, the Abbe number at the d line.
- Where a surface has two radii, y: is the one in the scanning plane (y-z) and x: the one across it
  (x-z). The patent prints no formula for the toric surface; close to the axis none is needed.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 67 | air | stop: scanning mirror |
| 2 | sphere | -76.03 | 12 | 1.70889/50.3 |  |
| 3 | toroid | y: -58.673, x: -37.391 | 7 | air |  |
| 4 | sphere | -56.589 | 9.9 | 1.69975/29.4 |  |
| 5 | sphere | infinity | 28 | 1.70889/50.3 |  |
| 6 | sphere | -96.4 | 4 | air |  |
| 7 | sphere | 852.516 | 20 | 1.51020/64.1 |  |
| 8 | sphere | -310.923 | 105 | air |  |
| 9 | cylinder | y: infinity, x: 140.233 | 10 | 1.51020/64.1 |  |
| 10 | sphere | infinity | 358.5487 | air |  |

Materials are index at 830 nm / Abbe number at the d line.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 380 | mm | 1.52 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The deflected line of light starts at the scanning mirror (surface 1). In the scanning plane the
  light comes in parallel. Across it the light starts from a line on the mirror and comes together
  at the same distance behind the lens, 3 times larger: this makes the spot insensitive to a tilt of
  the mirror.
- Misprint: for surface 7 the patent prints 852.516 in the scanning plane and 858.516 across it. The
  surface is not marked as toric, so one is wrong; 852.516 is used for both. The difference moves
  the focus by about 1 mm in 360.
- Across the scanning plane the calculated image lies 359.96 behind the last surface, magnification
  -3.028. Lens 1 has the focal length 281.75 in the scanning plane and 91.94 across it, ratio 3.064;
  the patent prints 3.06.
- The table was read by an AI from the text of the patent and traced before it was taken.
