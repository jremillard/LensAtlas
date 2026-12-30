# Relay lens with gradient glass for a rigid endoscope, embodiment 19

- lens: US5805345A/embodiment-19
- source: US5805345A
- example: Embodiment 19
- type: endoscope relay
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.08
- wavelength_um: 0.5876
- reading: AI

## Description

A relay for a rigid endoscope, which carries the image along the tube at natural size. The lenses of
gradient glass need far fewer parts than the usual rod lenses. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 5 from surface 1.
- Stop: 1.8 behind surface 3, the middle of the space.
- Numerical aperture at the object 0.08.
- Field: image heights up to 1.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.236 | 20 | 1.62004/36.2 |  |
| 2 | infinity | 3.6 | gradient 1 |  |
| 3 | infinity | 3.6 | air |  |
| 4 | infinity | 3.6 | gradient 1 |  |
| 5 | infinity | 20 | 1.62004/36.2 |  |
| 6 | -10.236 | 5 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.65 | -6.8587E-03 | 1.0032E-05 |
| 1 | 0.4861 | 1.66011 | -6.8716E-03 | 1.0051E-05 |
| 1 | 0.6563 | 1.64567 | -6.8531E-03 | 1.0024E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image distance |  | 5 | mm | 0.05 | printed | heading (BD), by symmetry |
| magnification | magnification |  | -1 |  | 0.02 | printed | claims: "approximately 1x" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- BD is the distance from the object to the first surface. The claims give a magnification of about
  1, so the image lies equally far behind the last surface.
- Stop: no diaphragm is mentioned. The text prints entrance and exit pupil at infinity (EP/IH and
  OP/IH), which asks for a stop in the middle of the symmetric lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
