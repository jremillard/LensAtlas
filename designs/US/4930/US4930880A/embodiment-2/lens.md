# Standard lens 50 mm F/1.8 with a meniscus graded along the axis, embodiment 2

- lens: US4930880A/embodiment-2
- source: US4930880A
- example: Embodiment 2
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.0
- f_number: 1.8
- wavelength_um: 0.5876
- reading: AI

## Description

A standard lens of the Gauss type for the 35 mm format. The index and the dispersion of one meniscus
change along the axis, so that this single lens corrects its own color error. From Olympus.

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
| 1 | 44.2431 | 3.9775 | 1.80610/40.95 |  |
| 2 | 230.9705 | 1.38 | air |  |
| 3 | 20.8843 | 3.7682 | 1.80610/40.95 |  |
| 4 | 35.3312 | 1.8509 | air |  |
| 5 | 50.7078 | 1.5447 | 1.80518/25.43 |  |
| 6 | 15.6581 | 14.4626 | air |  |
| 7 | -15.6874 | 6.6072 | gradient 1 |  |
| 8 | -22.3401 | 0.1634 | air |  |
| 9 | 167.7696 | 3.4774 | 1.77250/49.66 |  |
| 10 | -43.9944 | 35.33305 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.69895 |
| 1 | 0.5876 | N01 | 1.679E-02 |
| 1 | 0.5876 | N02 | -7.762E-06 |
| 1 | 0.4861 | N00 | 1.71462 |
| 1 | 0.4861 | N01 | 1.625E-02 |
| 1 | 0.4861 | N02 | -7.762E-06 |
| 1 | 0.6563 | N00 | 1.69142 |
| 1 | 0.6563 | N01 | 1.696E-02 |
| 1 | 0.6563 | N02 | -7.762E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.5 | printed | heading of embodiment 2 (tolerance: the rounding of the printed value) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index changes along the axis. Lengths along the axis count from the front vertex of the
  gradient lens, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
