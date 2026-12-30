# Gradient-index disc lens with spherical surfaces, NA 0.7

- lens: US4701032A/embodiment-63
- source: US4701032A
- example: Embodiment 63
- type: optical disc lens or collimator
- elements: 2
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.0
- numerical_aperture: 0.7
- wavelength_um: 0.78
- reading: AI

## Description

A lens for optical disc players, made by grinding a rod of gradient glass. Its two surfaces are
simple spheres; it is curved to the same side on both faces. The index of the glass changes with the
distance from the axis, and this does the work of an aspheric surface. The light goes through the
disc, which is part of the table. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- The patent gives the index as n² = N0² (1 - (g r)² + h4 (g r)⁴ + h6 (g r)⁶ + …). The table here
  has the same curve as a series for n(r) itself.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.4.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.289 | 1.56 | gradient |  |
| 2 | 47.625 | 0.055482 | air | working distance, not printed |
| 3 | infinity | 0.288 | 1.55 | disc |

Materials are gradient glass (the table below) and the index alone.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 | N5 | N6 | N7 | N8 | N9 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.78 | 1.65 | -2.423553E-01 | -6.058716825917E-02 | -1.998390512408E-02 | -4.047641091122E-03 | -1.328324541309E-03 | -4.647514160914E-04 | -1.660618587276E-04 | -6.25095482695E-05 | -2.416658624308E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | data of the embodiment |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The working distance is not printed. It is calculated so that the light comes to its focus on the
  far side of the disc.
- The lengths are scaled so that the focal length is 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
