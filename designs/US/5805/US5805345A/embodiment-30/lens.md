# Relay lens with gradient glass for a rigid endoscope, embodiment 30

- lens: US5805345A/embodiment-30
- source: US5805345A
- example: Embodiment 30
- type: endoscope relay
- elements: 3
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.1
- wavelength_um: 0.5876
- reading: AI

## Description

A relay for a rigid endoscope, which carries the image along the tube at natural size. The lenses of
gradient glass need far fewer parts than the usual rod lenses. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 7 from surface 1.
- Stop: 2.25 behind surface 3, the middle of the space.
- Numerical aperture at the object 0.1.
- Field: image heights up to 1.4.
- Wavelengths: 0.4358, 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.9452 | 25 | 1.67790/55.33 | asphere |
| 2 | infinity | 5.75 | air |  |
| 3 | infinity | 4.5 | gradient 1 |  |
| 4 | infinity | 5.75 | air |  |
| 5 | infinity | 25 | 1.67790/55.33 |  |
| 6 | -14.9452 | 7 | air | asphere |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 |
|---|---|---|
| 1 | 0 | -1.9269E-04 |
| 6 | 0 | 1.9269E-04 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.75 | -7.0916E-03 | 3.6023E-06 |
| 1 | 0.4358 | 1.76874 | -7.0982E-03 | 3.6139E-06 |
| 1 | 0.4861 | 1.76047 | -7.0958E-03 | 3.6044E-06 |
| 1 | 0.6563 | 1.74547 | -7.0898E-03 | 3.6014E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image distance |  | 7 | mm | 0.05 | printed | heading (BD), by symmetry |
| magnification | magnification |  | -1 |  | 0.02 | printed | claims: "approximately 1x" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- BD is the distance from the object to the first surface. The claims give a magnification of about
  1, so the image lies equally far behind the last surface.
- Stop: no diaphragm is mentioned. The text prints entrance and exit pupil at infinity (EP/IH and
  OP/IH), which asks for a stop in the middle of the symmetric lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
