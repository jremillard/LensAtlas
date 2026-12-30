# Endoscope objective with gradient glass, f = 1, embodiment 20

- lens: US5359456A/embodiment-20
- source: US5359456A
- example: Embodiment 20
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- f_number: 2.458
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

- Object at a distance of 15.1668 from surface 1.
- Stop: surface 3.
- F-number 2.458 (printed for the lens; the focal length divided by it is used as the entrance pupil
  diameter).
- Field: image heights up to 0.91.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: at the last surface, calculated.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4044 | 1.51633/64.15 |  |
| 2 | 0.9438 | 0.5741 | air |  |
| 3 | infinity | 0.3096 | air | stop |
| 4 | -5.4836 | 2.8977 | gradient 1 |  |
| 5 | -2.4791 | 1.3433 | gradient 2 |  |
| 6 | -1.6038 | 0.3992 | 1.51633/64.15 |  |
| 7 | infinity | 0 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.58913 | -1.9903E-01 | 8.6893E-05 |
| 1 | 0.4861 | 1.596 | -2.0194E-01 | 8.8187E-05 |
| 1 | 0.6563 | 1.58618 | -1.9778E-01 | 8.6338E-05 |
| 2 | 0.5876 | 1.6 | 5.5214E-02 | 5.7765E-06 |
| 2 | 0.4861 | 1.6105 | 6.526E-02 | 6.5394E-06 |
| 2 | 0.6563 | 1.5955 | 5.0909E-02 | 5.4495E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | heading of embodiment 20 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the image distance. The paraxial image falls on the flat last surface
  (within 0.01 mm), so that surface is taken as the image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
