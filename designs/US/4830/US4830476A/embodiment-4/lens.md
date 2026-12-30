# Compact two-group zoom lens with gradient glass, embodiment 4

- lens: US4830476A/embodiment-4
- source: US4830476A
- example: Embodiment 4
- type: zoom lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a compact 35 mm camera. The front group is positive, the rear group negative, and
only four lenses are used. Three of them are made of gradient glass whose index changes with the
distance from the axis. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 5.
- Aperture: see the table.
- Field: not given in the text.
- Wavelengths: 0.4358, 0.5876 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d9 |
|---|---|---|---|---|
| 1 | 36.2 | 4.5 | 13.695 | 8.18885 |
| 2 | 67.6 | 5.6 | 3.841 | 40.9032 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.5613 | 1.1342 | gradient 1 |  |
| 2 | 37.6416 | 10.7709 | air |  |
| 3 | 58.5584 | 5.1696 | gradient 2 |  |
| 4 | -21.6403 | 0.9675 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -33.6193 | 2.934 | gradient 3 |  |
| 7 | -19.6118 | 5.9777 | air |  |
| 8 | -12.6269 | 2.3749 | gradient 4 |  |
| 9 | -62.8678 | d9 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.68893 | 8.7251E-04 | 2.3573E-05 |
| 1 | 0.4358 | 1.71781 | 9.1E-04 | 2.4593E-05 |
| 2 | 0.5876 | 1.618 | -3.1862E-04 | -1.8883E-06 |
| 2 | 0.4358 | 1.63009 | -2.8957E-04 | -1.711E-06 |
| 3 | 0.5876 | 1.834 | 1.452E-03 | 3.2551E-06 |
| 3 | 0.4358 | 1.86227 | 1.494E-03 | 3.5592E-06 |
| 4 | 0.5876 | 1.755 | 3.4173E-05 | 3.4555E-08 |
| 4 | 0.4358 | 1.77296 | 5.8013E-05 | 5.8E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 67.6 | mm | 0.27 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
