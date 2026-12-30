# Endoscope objective with gradient glass, f = 1, embodiment 29

- lens: US5359456A/embodiment-29
- source: US5359456A
- example: Embodiment 29
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- f_number: 2.453
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope. A lens of gradient glass behind the stop has strong power
of its own, so few lenses are needed and the field is flat. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 17.2414 from surface 1.
- Stop: surface 4.
- F-number 2.453 (printed for the lens; the focal length divided by it is used as the entrance pupil
  diameter).
- Field: image heights up to 1.0345.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4023 | 1.84666/23.78 |  |
| 2 | -5.6322 | 0.4023 | 1.51633/64.15 |  |
| 3 | 0.8717 | 0.606 | air |  |
| 4 | infinity | 0 | air | stop |
| 5 | -6.2112 | 3.0465 | gradient 1 |  |
| 6 | -1.6142 | 1.577669 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.58913 | -1.1266E-01 | 1.1896E-02 | 2.9127E-03 |
| 1 | 0.4861 | 1.596 | -1.1398E-01 | 1.2035E-02 | 2.9467E-03 |
| 1 | 0.6563 | 1.58618 | -1.121E-01 | 1.1837E-02 | 2.8981E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | heading of embodiment 29 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In most embodiments of this patent the image lies on the flat last surface. Here it is a little
  behind the last surface, and the distance is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
