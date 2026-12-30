# Telephoto lens 100 mm F/2 with a meniscus graded along the axis, embodiment 4

- lens: US4930880A/embodiment-4
- source: US4930880A
- example: Embodiment 4
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100.0
- f_number: 2.0
- wavelength_um: 0.5876
- reading: AI

## Description

A short telephoto lens for the 35 mm format, of the Gauss type. The index and the dispersion of one
meniscus change along the axis, so that this single lens corrects its own color error. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index of the gradients with the columns term and value: n(r, z) = sum of N_ij r^i z^j. The term
  N20 is the coefficient of r², N01 the one of z. r is the distance from the axis, z is measured
  from the vertex of the surface where the glass begins, positive to the right.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.3111 | 7.1089 | 1.61700/62.79 |  |
| 2 | 503.9016 | 0.11 | air |  |
| 3 | 48.5555 | 5.9547 | 1.49700/81.61 |  |
| 4 | 108.1026 | 0.41 | air |  |
| 5 | 38.6597 | 11.7056 | 1.64250/58.37 |  |
| 6 | 42.6247 | 3.9061 | air |  |
| 7 | 72.8261 | 2.3045 | 1.76182/26.52 |  |
| 8 | 23.5483 | 20.7454 | air |  |
| 9 | -30.096 | 12.1049 | gradient 1 |  |
| 10 | -49.5372 | 0.6 | air |  |
| 11 | 176.5474 | 6.0637 | 1.69680/55.52 |  |
| 12 | -72.0034 | 49.33505 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.58144 |
| 1 | 0.5876 | N01 | 1.1512E-02 |
| 1 | 0.4861 | N00 | 1.59149 |
| 1 | 0.4861 | N01 | 1.1548E-02 |
| 1 | 0.6563 | N00 | 1.57722 |
| 1 | 0.6563 | N01 | 1.1498E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.5 | printed | heading of embodiment 4 (tolerance: the rounding of the printed value) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index changes along the axis. Lengths along the axis count from the front vertex of the
  gradient lens, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
