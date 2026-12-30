# Relay lens with gradient glass for a rigid endoscope, embodiment 29

- lens: US5805345A/embodiment-29
- source: US5805345A
- example: Embodiment 29
- type: endoscope relay
- elements: 5
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.14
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
- Stop: 2.48045 behind surface 4, the middle of the space.
- Numerical aperture at the object 0.14.
- Field: image heights up to 2.8.
- Wavelengths: 0.4358, 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.8891 | 2.5413 | 1.88300/40.78 |  |
| 2 | 5.5378 | 36.1778 | 1.59551/39.21 |  |
| 3 | -185.1032 | 1.215 | air |  |
| 4 | infinity | 4.9609 | gradient 1 |  |
| 5 | infinity | 1.215 | air |  |
| 6 | 185.1032 | 36.1778 | 1.59551/39.21 |  |
| 7 | -5.5378 | 2.5413 | 1.88300/40.78 |  |
| 8 | -10.8891 | 5 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.6 | -5.9457E-03 | 1.2891E-06 | 1.5908E-09 |
| 1 | 0.4358 | 1.61696 | -5.9912E-03 | 1.299E-06 | 1.603E-09 |
| 1 | 0.4861 | 1.60933 | -5.9745E-03 | 1.2953E-06 | 1.5985E-09 |
| 1 | 0.6563 | 1.596 | -5.9334E-03 | 1.2864E-06 | 1.5875E-09 |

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
