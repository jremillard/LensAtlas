# Endoscope objective with gradient glass, f = 1, embodiment 30

- lens: US5359456A/embodiment-30
- source: US5359456A
- example: Embodiment 30
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- f_number: 2.464
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope. The image lies on the flat last surface, where an image
guide or a sensor can be cemented on. A lens of gradient glass behind the stop has strong power of
its own, so few lenses are needed and the field is flat. The image has to come out on the last
surface, which is a sharp test of the gradient. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 17.5029 from surface 1.
- Stop: surface 4.
- F-number 2.464 (printed for the lens; the focal length divided by it is used as the entrance pupil
  diameter).
- Field: image heights up to 1.0502.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: at the last surface, calculated.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4084 | 1.84666/23.78 |  |
| 2 | -5.6009 | 0.3501 | 1.51633/64.15 |  |
| 3 | 0.8614 | 0.8279 | air |  |
| 4 | infinity | 0 | air | stop |
| 5 | 19.1703 | 2.4563 | gradient 1 |  |
| 6 | -1.8041 | 0.6483 | air |  |
| 7 | 1.8563 | 0.8922 | 1.51633/64.15 |  |
| 8 | -2.1004 | 1.0519 | 1.84666/23.78 |  |
| 9 | infinity | 0 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.58913 | -8.8999E-02 | -2.3419E-03 |
| 1 | 0.4861 | 1.596 | -9.0037E-02 | -2.3692E-03 |
| 1 | 0.6563 | 1.58618 | -8.8554E-02 | -2.3302E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | heading of embodiment 30 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the image distance. The paraxial image falls on the flat last surface
  (within 0.01 mm), so that surface is taken as the image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
