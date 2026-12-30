# Endoscope objective with gradient glass, f = 1, embodiment 6

- lens: US5359456A/embodiment-6
- source: US5359456A
- example: Embodiment 6
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- f_number: 2.523
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope. The image lies on the flat last surface, where an image
guide or a sensor can be cemented on. A lens of gradient glass is in the front group, before the
stop, and takes away the color of the edge of the picture. The image has to come out on the last
surface, which is a sharp test of the gradient. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 15.213 from surface 1.
- Stop: surface 3.
- F-number 2.523 (printed for the lens; the focal length divided by it is used as the entrance pupil
  diameter).
- Field: image heights up to 0.9128.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: at the last surface, calculated.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5071 | gradient 1 |  |
| 2 | 0.7535 | 1.0775 | air |  |
| 3 | infinity | 0.0005 | air | stop |
| 4 | 5.2886 | 2.3381 | 1.88300/40.78 |  |
| 5 | -2.1678 | 1.0891 | air |  |
| 6 | 1.7738 | 1.0754 | 1.58913/61.18 |  |
| 7 | -1.7895 | 2.298 | 1.84666/23.78 |  |
| 8 | infinity | 0 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 |
|---|---|---|---|
| 1 | 0.5876 | 1.67 | -4.861E-02 |
| 1 | 0.4861 | 1.68563 | -5.5415E-02 |
| 1 | 0.6563 | 1.6633 | -4.5693E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | heading of embodiment 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the image distance. The paraxial image falls on the flat last surface
  (within 0.01 mm), so that surface is taken as the image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
