# Endoscope objective with gradient glass, f = 1, embodiment 17

- lens: US5359456A/embodiment-17
- source: US5359456A
- example: Embodiment 17
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- f_number: 2.489
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope. Lenses of gradient glass behind the stop correct the color
of the edge of the picture. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 15.4162 from surface 1.
- Stop: surface 3.
- F-number 2.489 (printed for the lens; the focal length divided by it is used as the entrance pupil
  diameter).
- Field: image heights up to 0.925.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4111 | 1.51633/64.15 |  |
| 2 | 0.8742 | 0.5999 | air |  |
| 3 | infinity | 0.2936 | air | stop |
| 4 | -5.2559 | 2.9469 | gradient 1 |  |
| 5 | -2.6604 | 1.4602 | gradient 2 |  |
| 6 | -4.6635 | 0.2856722 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.58913 | -1.9231E-01 | -4.3672E-07 |
| 1 | 0.4861 | 1.596 | -1.9512E-01 | -4.4323E-07 |
| 1 | 0.6563 | 1.58618 | -1.9111E-01 | -4.3394E-07 |
| 2 | 0.5876 | 1.6 | 5.9309E-02 | 9.3537E-06 |
| 2 | 0.4861 | 1.6105 | 6.7419E-02 | 1.0589E-05 |
| 2 | 0.6563 | 1.5955 | 5.5834E-02 | 8.8242E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | heading of embodiment 17 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In most embodiments of this patent the image lies on the flat last surface. Here it is a little
  behind the last surface, and the distance is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
