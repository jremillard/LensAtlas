# Endoscope objective with gradient glass, f = 1, embodiment 10

- lens: US5359456A/embodiment-10
- source: US5359456A
- example: Embodiment 10
- type: endoscope objective
- elements: 2
- surfaces: sphere
- materials: radial gradient index
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- f_number: 2.426
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope. A lens of gradient glass is in the front group, before the
stop, and takes away the color of the edge of the picture. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 16.2162 from surface 1.
- Stop: surface 3.
- F-number 2.426 (printed for the lens; the focal length divided by it is used as the entrance pupil
  diameter).
- Field: image heights up to 0.973.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4324 | gradient 1 |  |
| 2 | 1.1864 | 0.5295 | air |  |
| 3 | infinity | 0 | air | stop |
| 4 | -5.3805 | 2.9358 | gradient 2 |  |
| 5 | -1.7351 | 1.469509 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.67 | -5.1596E-02 | 0 | 0 |
| 1 | 0.4861 | 1.68563 | -6.9655E-02 | 0 | 0 |
| 1 | 0.6563 | 1.6633 | -4.3857E-02 | 0 | 0 |
| 2 | 0.5876 | 1.58913 | -1.3144E-01 | 1.4756E-02 | -4.0818E-03 |
| 2 | 0.4861 | 1.596 | -1.3297E-01 | 1.4928E-02 | -4.1295E-03 |
| 2 | 0.6563 | 1.58618 | -1.3078E-01 | 1.4682E-02 | -4.0614E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | heading of embodiment 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In most embodiments of this patent the image lies on the flat last surface. Here it is a little
  behind the last surface, and the distance is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
