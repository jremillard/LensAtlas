# Endoscope objective with gradient glass, f = 1, embodiment 23

- lens: US5359456A/embodiment-23
- source: US5359456A
- example: Embodiment 23
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- f_number: 2.419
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

- Object at a distance of 15.5602 from surface 1.
- Stop: surface 3.
- F-number 2.419 (printed for the lens; the focal length divided by it is used as the entrance pupil
  diameter).
- Field: image heights up to 0.9336.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: at the last surface, calculated.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4149 | 1.51633/64.15 |  |
| 2 | 0.8486 | 0.8113 | air |  |
| 3 | infinity | 0 | air | stop |
| 4 | -55.8404 | 2.1747 | gradient 1 |  |
| 5 | -1.6947 | 0.3192 | air |  |
| 6 | 7.3237 | 2.7851 | gradient 2 |  |
| 7 | infinity | 0 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 |
|---|---|---|---|
| 1 | 0.5876 | 1.58913 | -9.5019E-02 |
| 1 | 0.4861 | 1.596 | -9.6128E-02 |
| 1 | 0.6563 | 1.58618 | -9.4544E-02 |
| 2 | 0.5876 | 1.58913 | -2.5906E-02 |
| 2 | 0.4861 | 1.596 | -2.6209E-02 |
| 2 | 0.6563 | 1.58618 | -2.5777E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | heading of embodiment 23 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the image distance. The paraxial image falls on the flat last surface
  (within 0.01 mm), so that surface is taken as the image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
