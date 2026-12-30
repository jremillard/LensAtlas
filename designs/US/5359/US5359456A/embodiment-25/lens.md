# Endoscope objective with gradient glass, f = 1, embodiment 25

- lens: US5359456A/embodiment-25
- source: US5359456A
- example: Embodiment 25
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- f_number: 2.511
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

- Object at a distance of 15.7729 from surface 1.
- Stop: surface 3.
- F-number 2.511 (printed for the lens; the focal length divided by it is used as the entrance pupil
  diameter).
- Field: image heights up to 0.9464.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: at the last surface, calculated.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4206 | 1.51633/64.15 |  |
| 2 | 0.7425 | 0.5256 | air |  |
| 3 | infinity | 0 | air | stop |
| 4 | -22.5089 | 2.1125 | gradient 1 |  |
| 5 | -1.5555 | 0.9786 | air |  |
| 6 | 2.362 | 0.7653 | 1.58913/61.18 |  |
| 7 | -2.6288 | 1.0652 | 1.84666/23.78 |  |
| 8 | infinity | 0 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.58913 | -1.192E-01 | -6.9327E-03 |
| 1 | 0.4861 | 1.596 | -1.2059E-01 | -7.0136E-03 |
| 1 | 0.6563 | 1.58618 | -1.186E-01 | -6.8981E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | heading of embodiment 25 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the image distance. The paraxial image falls on the flat last surface
  (within 0.01 mm), so that surface is taken as the image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
