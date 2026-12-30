# Relay lens with gradient glass for a rigid endoscope, embodiment 1

- lens: US5805345A/embodiment-1
- source: US5805345A
- example: Embodiment 1
- type: endoscope relay
- elements: 2
- surfaces: sphere
- materials: radial gradient index
- configurations: 1
- object: finite
- numerical_aperture: 0.06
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

- Object at a distance of 10.2 from surface 1.
- Stop: 13.29 behind surface 2, calculated.
- Numerical aperture at the object 0.06.
- Field: image heights up to 1.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -28.3213 | 18.2917 | gradient 1 |  |
| 2 | -91.2495 | 20.0021 | air |  |
| 3 | 68.0258 | 21.5075 | gradient 2 |  |
| 4 | -19.4239 | 10.2 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.6 | -2.1421E-03 | 1.7729E-06 |
| 1 | 0.4861 | 1.60764 | -2.1488E-03 | 1.6877E-06 |
| 1 | 0.6563 | 1.59673 | -2.1392E-03 | 1.8093E-06 |
| 2 | 0.5876 | 1.7 | -6.4762E-04 | 2.7824E-06 |
| 2 | 0.4861 | 1.714 | -6.3173E-04 | 2.3804E-06 |
| 2 | 0.6563 | 1.694 | -6.5443E-04 | 3.8728E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image distance |  | 10.2 | mm | 0.05 | printed | heading (BD), by symmetry |
| magnification | magnification |  | -1 |  | 0.02 | printed | claims: "approximately 1x" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- BD is the distance from the object to the first surface. The claims give a magnification of about
  1, so the image lies equally far behind the last surface.
- For the second gradient lens the text loses the exponent of N40 in the C and F lines ("0.38728 x
  10^-"). It is taken as 10^-5, as in the d line. The C value still looks too large beside the
  others.
- Stop: no diaphragm is mentioned. The text prints entrance and exit pupil at infinity (EP/IH and
  OP/IH). Both are there if the stop stands where rays parallel to the axis cross it, which is
  calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
