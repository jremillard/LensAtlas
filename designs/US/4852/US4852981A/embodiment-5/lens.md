# Gradient-index plate with a plano-convex lens, f/2

- lens: US4852981A/embodiment-5
- source: US4852981A
- example: Embodiment 5
- type: optical disc lens or collimator
- elements: 2
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.0
- f_number: 2.0
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for disc players or for making the light of a laser diode parallel. The first part is a flat
plate of gradient glass that has almost no power near the axis; it only corrects the errors of the
second part, a simple lens with one flat and one round side. The round side is centered on the
middle of the plate. From Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index: the patent does not name the wavelength.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | gradient |  |
| 2 | infinity | 6.29487 | 1.7 |  |
| 3 | -7 | 10 | air |  |

Materials are gradient glass (the table below) and the index alone.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 | N5 |
|---|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7 | 0 | 4.91497E-04 | 1.06678E-05 | 2.64244E-07 | 1.09296E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | head of Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The wavelength of the indexes is not printed; the d line is assumed.
- The table was read by an AI from the text of the patent and traced before it was taken.
