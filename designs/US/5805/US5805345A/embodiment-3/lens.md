# Relay lens with gradient glass for a rigid endoscope, embodiment 3

- lens: US5805345A/embodiment-3
- source: US5805345A
- example: Embodiment 3
- type: endoscope relay
- elements: 2
- surfaces: sphere
- materials: radial gradient index
- configurations: 1
- object: finite
- numerical_aperture: 0.08
- wavelength_um: 0.5876
- reading: AI

## Description

A relay for a rigid endoscope, which carries the image along the tube at natural size. Two lenses of
gradient glass need far fewer parts than the usual rod lenses. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 4.5 from surface 1.
- Stop: 10.82 behind surface 2, calculated.
- Numerical aperture at the object 0.08.
- Field: image heights up to 1.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.5249 | 11.7245 | gradient 1 |  |
| 2 | -18.6753 | 21.4743 | air |  |
| 3 | 21.4531 | 12.3012 | gradient 1 |  |
| 4 | 10.2969 | 4.5 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.6 | -4.6717E-03 | -1.0833E-06 | -3.7649E-08 |
| 1 | 0.4861 | 1.60764 | -4.6717E-03 | -1.1119E-06 | -3.829E-08 |
| 1 | 0.6563 | 1.59673 | -4.6717E-03 | -1.0717E-06 | -3.7254E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image distance |  | 4.5 | mm | 0.05 | printed | heading (BD), by symmetry |
| magnification | magnification |  | -1 |  | 0.02 | printed | claims: "approximately 1x" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- BD is the distance from the object to the first surface. The claims give a magnification of about
  1, so the image lies equally far behind the last surface.
- The patent gives one table for both gradient lenses.
- Stop: no diaphragm is mentioned. The text prints entrance and exit pupil at infinity (EP/IH and
  OP/IH). Both are there if the stop stands where rays parallel to the axis cross it, which is
  calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
