# Endoscope objective with gradient glass, f = 1, embodiment 18

- lens: US5359456A/embodiment-18
- source: US5359456A
- example: Embodiment 18
- type: endoscope objective
- elements: 3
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
guide or a sensor can be cemented on. Lenses of gradient glass behind the stop correct the color of
the edge of the picture. The image has to come out on the last surface, which is a sharp test of the
gradient. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 14.7509 from surface 1.
- Stop: surface 3.
- F-number 2.464 (printed for the lens; the focal length divided by it is used as the entrance pupil
  diameter).
- Field: image heights up to 0.8851.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: at the last surface, calculated.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3934 | 1.51633/64.15 |  |
| 2 | 1.1106 | 0.4598 | air |  |
| 3 | infinity | 0.3388 | air | stop |
| 4 | -6.2999 | 2.8251 | gradient 1 |  |
| 5 | -2.7975 | 1.6187 | gradient 2 |  |
| 6 | infinity | 0 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7 | -2.074E-01 | 2.3897E-03 | -3.901E-04 |
| 1 | 0.4861 | 1.70891 | -2.1007E-01 | 2.4509E-03 | -3.9491E-04 |
| 1 | 0.6563 | 1.69618 | -2.0626E-01 | 2.3635E-03 | -3.8803E-04 |
| 2 | 0.5876 | 1.6 | 4.2094E-02 | -9.8469E-03 | 7.4697E-05 |
| 2 | 0.4861 | 1.6105 | 5.0891E-02 | -1.1828E-02 | 9.9162E-05 |
| 2 | 0.6563 | 1.5955 | 3.8324E-02 | -8.9978E-03 | 6.4212E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | heading of embodiment 18 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the image distance. The paraxial image falls on the flat last surface
  (within 0.01 mm), so that surface is taken as the image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
