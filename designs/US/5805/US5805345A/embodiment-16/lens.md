# Three relays in a row with gradient glass for a rigid endoscope, embodiment 16

- lens: US5805345A/embodiment-16
- source: US5805345A
- example: Embodiment 16
- type: endoscope relay
- elements: 6
- surfaces: sphere
- materials: radial gradient index
- configurations: 1
- object: finite
- numerical_aperture: 0.072
- wavelength_um: 0.5876
- reading: AI

## Description

Three equal relays in a row for a rigid endoscope, which carry the image along the tube at natural
size. The lenses of gradient glass need far fewer parts than the usual rod lenses. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 4.9 from surface 1.
- Stop: 6.3922 behind surface 6, the middle of the space.
- Numerical aperture at the object 0.072.
- Field: image heights up to 1.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 138.4818 | 21.4578 | gradient 1 |  |
| 2 | -43.0312 | 12.7844 | air |  |
| 3 | 43.0312 | 21.4578 | gradient 1 |  |
| 4 | -138.4818 | 9.8 | air |  |
| 5 | 138.4818 | 21.4578 | gradient 1 |  |
| 6 | -43.0312 | 12.7844 | air |  |
| 7 | 43.0312 | 21.4578 | gradient 1 |  |
| 8 | -138.4818 | 9.8 | air |  |
| 9 | 138.4818 | 21.4578 | gradient 1 |  |
| 10 | -43.0312 | 12.7844 | air |  |
| 11 | 43.0312 | 21.4578 | gradient 1 |  |
| 12 | -138.4818 | 4.9 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.633 | -1.8213E-03 | -9.0575E-06 | 3.8202E-07 |
| 1 | 0.4861 | 1.6437 | -1.8213E-03 | -9.0577E-06 | 3.8203E-07 |
| 1 | 0.6563 | 1.62841 | -1.8213E-03 | -9.0574E-06 | 3.8202E-07 |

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
- Stop: no diaphragm is mentioned. The text wants entrance and exit pupil far away. In the single
  relay, embodiment 4, they are at infinity, which asks for a stop in its middle. Here the middle
  of the second relay is taken; the other two hold its images.
- The table was read by an AI from the text of the patent and traced before it was taken.
