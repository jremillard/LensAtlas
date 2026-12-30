# Zoom lens 41 to 78 mm with a meniscus graded along the axis, embodiment 3

- lens: US4930880A/embodiment-3
- source: US4930880A
- example: Embodiment 3
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for the 35 mm format. The index and the dispersion of one meniscus change along the
axis, so that this single lens corrects its own color error. From Olympus.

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
- Aperture: see the table.
- Field: not given in the text.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d14 | d16 |
|---|---|---|---|---|---|
| 1 | 41 | 3.3 | 27.677 | 2.116 | 41.0176 |
| 2 | 55.7 | not given | 12.552 | 10.11 | 41.0156 |
| 3 | 78 | 5.3 | 0.5 | 25.514 | 37.5282 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.0823 | 3.9834 | 1.69680/55.52 |  |
| 2 | 18.4813 | 10 | air |  |
| 3 | -70.245 | 1.5 | 1.69680/55.52 |  |
| 4 | -345.0079 | 0.1 | air |  |
| 5 | 23.8517 | 2.5 | 1.78472/25.68 |  |
| 6 | 27.3983 | d6 | air |  |
| 7 | 21.6481 | 3.7092 | 1.65160/58.67 |  |
| 8 | -101.102 | 2.2674 | air |  |
| 9 | 28 | 4 | gradient 1 |  |
| 10 | 32 | 1.3 | air |  |
| 11 | -43.3239 | 3.4969 | 1.83400/37.16 |  |
| 12 | 20.0152 | 1.8112 | air |  |
| 13 | 73.6961 | 2.1579 | 1.72342/38.03 |  |
| 14 | -31.7613 | d14 | air |  |
| 15 | -15.4024 | 1.6337 | 1.50137/56.40 |  |
| 16 | -15.8664 | d16 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.69974 |
| 1 | 0.5876 | N01 | -5.4275E-02 |
| 1 | 0.5876 | N02 | 3.6116E-05 |
| 1 | 0.4861 | N00 | 1.70537 |
| 1 | 0.4861 | N01 | -5.4781E-02 |
| 1 | 0.4861 | N02 | 4.9827E-04 |
| 1 | 0.6563 | N00 | 1.69303 |
| 1 | 0.6563 | N01 | -5.4713E-02 |
| 1 | 0.6563 | N02 | -7.8837E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41 | mm | 0.164 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 55.7 | mm | 0.223 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index changes along the axis. Lengths along the axis count from the front vertex of the
  gradient lens, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
