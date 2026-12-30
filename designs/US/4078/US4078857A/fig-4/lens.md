# Zoom lens, 16 elements, 7.28 to 55.46 mm

- lens: US4078857A/fig-4
- source: US4078857A
- example: Table for FIG. 4 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 7.28 to 55.46
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vockenhuber; Karl from the patent "Optical system". It has 16 elements with spherical
surfaces only. The focal length is 7.28 to 55.46 mm. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d8 | d13 | d18 | d30 |
|---|---|---|---|---|---|
| 1 | 7.28 | 0.8 | 41.8 | 2.8 | 14.7817 |
| 2 | 55.46 | 29.3 | 2 | 14.1 | 14.81375 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -67.2 | 1.9 | 1.805 / 25.4 | element 1 |
| 2 | 105 | 1.9 | air |  |
| 3 | 116 | 8.3 | 1.574 / 56.4 | element 2 |
| 4 | -60.8 | 4.9 | air |  |
| 5 | 187 | 4.4 | 1.643 / 48 | element 3 |
| 6 | -187 | 0.1 | air |  |
| 7 | 45.4 | 5.7 | 1.656 / 50.9 | element 4 |
| 8 | 166 | d8 | air |  |
| 9 | 93.2 | 3.8 | 1.805 / 25.4 | element 5 |
| 10 | -52.2 | 1 | 1.62 / 60.3 | element 6 |
| 11 | 16.6 | 4.9 | air |  |
| 12 | -37.9 | 1 | 1.744 / 44.8 | element 7 |
| 13 | 41.2 | d13 | air |  |
| 14 | 77.7 | 0.8 | 1.741 / 27.6 | element 8 |
| 15 | 30 | 3.8 | 1.652 / 44.9 | element 9 |
| 16 | -30 | 0.1 | air |  |
| 17 | 19.9 | 2.7 | 1.72 / 50.4 | element 10 |
| 18 | 78.2 | d18 | air |  |
| 19 | -41.1 | 0.9 | 1.62 / 60.3 | element 11 |
| 20 | 17.4 | 1.9 | air |  |
| 21 | infinity | 8.2 | 1.569 / 56.1 | element 12 |
| 22 | infinity | 5.05 | air |  |
| 23 | 17.8 | 4.2 | 1.57 / 49.5 | element 13 |
| 24 | -49.7 | 3.5 | air |  |
| 25 | -16.5 | 2.4 | 1.847 / 23.8 | element 14 |
| 26 | 16.5 | 1.35 | air |  |
| 27 | -585 | 3.8 | 1.569 / 63.1 | element 15 |
| 28 | -12.4 | 0.2 | air |  |
| 29 | 18.9 | 3.1 | 1.62 / 60.3 | element 16 |
| 30 | -23.3 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.28 | mm | 0.0291 | printed | Table for FIG. 4 in text.md |
| f_2 | focal length | position 2 | 55.46 | mm | 0.222 | printed | Table for FIG. 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first lens table of this patent is not filed here: US4110005A table B (objective without
  attachment) has the same numbers.
- Surfaces 21 and 22 are flat (beam splitter to the finder).
- The patent prints only the first and last value of the variable spaces, and no F-number for this
  lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
