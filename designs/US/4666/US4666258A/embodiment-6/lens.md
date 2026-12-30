# Afocal zoom lens for a microscope, magnification 0.36 to 3.09

- lens: US4666258A/embodiment-6
- source: US4666258A
- example: Embodiment 6, in text.md
- type: afocal telescope
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

The zoom part of a microscope. It stands between the objective and the lens that forms the image,
and changes the magnification about 8.5 times. Four groups, of which two or three move. By Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves parallel. The last thickness is a free choice.

| position | d3 | d8 | d13 |
|---|---|---|---|
| 1 | 0.042 | 1.01 | 0.103 |
| 2 | 0.503 | 0.1 | 0.553 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.6785 | 0.041 | 1.497 / 81.6 |  |
| 2 | -0.4757 | 0.025 | 1.6445 / 40.8 |  |
| 3 | -1.2253 | d3 | air |  |
| 4 | -0.8372 | 0.025 | 1.78472 / 25.7 |  |
| 5 | -0.2964 | 0.019 | 1.48749 / 70.2 |  |
| 6 | 0.6364 | 0.015 | air |  |
| 7 | -0.4158 | 0.019 | 1.6228 / 57.1 |  |
| 8 | 0.6018 | d8 | air |  |
| 9 | 0.4625 | 0.02 | 1.74 / 28.3 |  |
| 10 | 0.2689 | 0.041 | 1.4645 / 65.9 |  |
| 11 | -0.5255 | 0.002 | air |  |
| 12 | 0.6642 | 0.02 | 1.48749 / 70.2 |  |
| 13 | 1.701 | d13 | air |  |
| 14 | 3.0806 | 0.02 | 1.78472 / 25.7 |  |
| 15 | 0.4844 | 0.031 | air |  |
| 16 | -0.1911 | 0.02 | 1.58904 / 53.2 |  |
| 17 | 0.276 | 0.053 | 1.60342 / 38.0 |  |
| 18 | -0.2357 | 0.3 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | position 1 | 0.3589 |  | 0.006 | printed | f = 1 divided by 2.786 |
| angular_magnification_2 | angular magnification | position 2 | 3.051 |  | 0.06 | printed | f = 8.5 divided by 2.786 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled so that it gives a focal length of 1 together with the imaging
  lens of the patent (focal length 2.786) at the wide end. The unit is called mm here.
- Light from the objective comes in parallel and leaves parallel. The angular magnification is the
  focal length of the whole divided by 2.786. The table prints 1 to 8.5 for the whole. The values
  come out within 1.2 % at the wide and 2 % at the long end; the table has only three or four
  digits.
- The patent prints the focal lengths of the groups 2, 3 and 4 as -0.284, 0.499 and -0.714 times
  that of group 1. The table gives the same.
- The table was read by an AI from the text of the patent and traced before it was taken.
