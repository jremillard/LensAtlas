# Relay lens with gradient glass for a rigid endoscope, embodiment 28

- lens: US5805345A/embodiment-28
- source: US5805345A
- example: Embodiment 28
- type: endoscope relay
- elements: 3
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.129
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
- Stop: 4.9748 behind surface 3, the middle of the space.
- Numerical aperture at the object 0.129.
- Field: image heights up to 2.81.
- Wavelengths: 0.4358, 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.3019 | 37.8418 | 1.62004/36.25 |  |
| 2 | infinity | 4.6852 | air |  |
| 3 | infinity | 9.9496 | gradient 1 |  |
| 4 | infinity | 4.6852 | air |  |
| 5 | infinity | 37.8418 | 1.62004/36.25 |  |
| 6 | -19.3019 | 5 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.633 | -2.8699E-03 | 5.8235E-07 | 7.4915E-10 |
| 1 | 0.4358 | 1.62689 | -2.8913E-03 | 5.8675E-07 | 7.5476E-10 |
| 1 | 0.4861 | 1.6437 | -2.8834E-03 | 5.8514E-07 | 7.5271E-10 |
| 1 | 0.6563 | 1.62841 | -2.8641E-03 | 5.8116E-07 | 7.4759E-10 |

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
- The index at the g line, 1.62689, is printed below that of the C line and cannot be right. It
  should be about 1.652. It is kept as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
