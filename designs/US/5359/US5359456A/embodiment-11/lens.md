# Endoscope objective with gradient glass, f = 1, embodiment 11

- lens: US5359456A/embodiment-11
- source: US5359456A
- example: Embodiment 11
- type: endoscope objective
- elements: 2
- surfaces: sphere
- materials: radial gradient index
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- f_number: 2.471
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

- Object at a distance of 15.7398 from surface 1.
- Stop: surface 3.
- F-number 2.471 (printed for the lens; the focal length divided by it is used as the entrance pupil
  diameter).
- Field: image heights up to 0.9444.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | gradient 1 |  |
| 2 | 1.3155 | 0.3601 | air |  |
| 3 | infinity | 0 | air | stop |
| 4 | -3.6526 | 2.7172 | gradient 2 |  |
| 5 | -2.1371 | 1.177094 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.75 | -5.4E-02 | 0 | 0 |
| 1 | 0.4861 | 1.7675 | -6.66E-02 | 0 | 0 |
| 1 | 0.6563 | 1.7425 | -4.86E-02 | 0 | 0 |
| 2 | 0.5876 | 1.58913 | -1.866E-01 | 1.6009E-02 | -8.5767E-03 |
| 2 | 0.4861 | 1.596 | -1.8878E-01 | 1.6196E-02 | -8.6768E-03 |
| 2 | 0.6563 | 1.58618 | -1.8567E-01 | 1.5929E-02 | -8.5338E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | heading of embodiment 11 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In most embodiments of this patent the image lies on the flat last surface. Here it is a little
  behind the last surface, and the distance is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
