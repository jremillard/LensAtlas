# Relay lens with gradient glass for a rigid endoscope, embodiment 20

- lens: US5805345A/embodiment-20
- source: US5805345A
- example: Embodiment 20
- type: endoscope relay
- elements: 3
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.072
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

- Object at a distance of 4.9 from surface 1.
- Stop: 6.265 behind surface 3, calculated.
- Numerical aperture at the object 0.072.
- Field: image heights up to 1.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.3199 | 19.0986 | 1.74100/52.68 |  |
| 2 | -43.1055 | 3.3468 | air |  |
| 3 | -1079.4567 | 7.9216 | gradient 1 |  |
| 4 | -17.1483 | 6.2317 | air |  |
| 5 | 43.1055 | 19.0986 | 1.74100/52.68 |  |
| 6 | -14.3199 | 4.9 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.633 | -1.7953E-03 | 3.7037E-06 | -4.3703E-07 |
| 1 | 0.4861 | 1.6437 | -1.7496E-03 | 3.7052E-06 | -4.3703E-08 |
| 1 | 0.6563 | 1.62841 | -1.8149E-03 | 3.7031E-06 | -4.3703E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image distance |  | 4.9 | mm | 0.05 | printed | heading (BD), by symmetry |
| magnification | magnification |  | -1 |  | 0.02 | printed | claims: "approximately 1x" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- BD is the distance from the object to the first surface. The claims give a magnification of about
  1, so the image lies equally far behind the last surface.
- Stop: no diaphragm is mentioned. The text prints entrance and exit pupil at infinity (EP/IH and
  OP/IH). Both are there if the stop stands where rays parallel to the axis cross it, which is
  calculated.
- N30 (r^6) is printed as -4.3703 x 10^-7 at the d line but x 10^-8 at the C and F lines. One of
  the powers of ten is wrong; the text does not show which, so all are kept.
- The table was read by an AI from the text of the patent and traced before it was taken.
