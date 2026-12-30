# Relay lens with gradient glass for a rigid endoscope, embodiment 21

- lens: US5805345A/embodiment-21
- source: US5805345A
- example: Embodiment 21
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
- Stop: 6.157 behind surface 3, calculated.
- Numerical aperture at the object 0.072.
- Field: image heights up to 1.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.3229 | 19.0701 | 1.74100/52.68 |  |
| 2 | -21.5459 | 3.4341 | air |  |
| 3 | 260.2656 | 7.9877 | gradient 1 |  |
| 4 | -25.8154 | 6.1379 | air |  |
| 5 | 21.5459 | 19.0701 | 1.74100/52.68 |  |
| 6 | -15.3229 | 4.9 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.633 | -8.7926E-04 | 2.6018E-06 | 5.2786E-07 |
| 1 | 0.4861 | 1.6437 | -8.159E-04 | 2.4143E-06 | 4.8982E-07 |
| 1 | 0.6563 | 1.62841 | -9.0642E-04 | 2.6822E-06 | 5.4416E-07 |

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
- The table was read by an AI from the text of the patent and traced before it was taken.
