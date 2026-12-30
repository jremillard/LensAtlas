# Objective and relay rod of gradient glass for a borescope

- lens: US5457576A/objective-and-relay
- source: US5457576A
- example: Tables 1, 2 and 4
- type: endoscope objective with relay
- elements: 3
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The front part of a thin viewing scope. Two equal plano-convex lenses make a small image, and one
long rod of gradient glass carries it to its other end at natural size. The dispersion of the rod is
negative, so it corrects the axial color of the objective. From Gradient Lens Corporation.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 22.25 from surface 1.
- Stop: surface 1. The patent has the aperture stop in contact with the first lens.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.95 | 1.620409 | aperture stop |
| 2 | -3.2 | 0 | air | touches the next lens |
| 3 | 3.2 | 3.95 | 1.620409 |  |
| 4 | infinity | 0 | air | touches the rod |
| 5 | infinity | 68 | gradient 1 | relay rod |
| 6 | infinity | 0.9996487 | air |  |

Materials are the index at the d line, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 |
|---|---|---|---|
| 1 | 0.5876 | 1.5342 | -1.597E-03 |
| 1 | 0.6563 | 1.5311 | -1.6E-03 |
| 1 | 0.4861 | 1.5409 | -1.591E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image distance |  | 0.999652 | mm | 0.004 | printed | table 4: "paraxial image 2" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. With 22.25 mm both printed places come out: the image of the
  two objective lenses lies 0.4421 mm behind the flat face of the second lens (printed 0.442116) and
  the image behind the rod at 0.9997 mm (printed 0.999652).
- The coupler lens of table 3 is left out. Its three lenses touch only at their rims, and the patent
  does not print the air gaps on the axis. Without them its image does not lie where the table has
  it.
- The indexes of the two lenses at the C, d and F lines are 1.617272, 1.620409 and 1.627560.
- The table was read by an AI from the text of the patent and traced before it was taken.
