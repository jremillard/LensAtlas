# Afocal zoom lens for a microscope, magnification 0.36 to 3.07

- lens: US4666258A/embodiment-11
- source: US4666258A
- example: Embodiment 11, in text.md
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
| 1 | 0.035 | 1.08 | 0.029 |
| 2 | 0.505 | 0.076 | 0.563 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.6603 | 0.041 | 1.50137 / 56.4 |  |
| 2 | -0.592 | 0.024 | 1.76182 / 26.52 |  |
| 3 | -1.2931 | d3 | air |  |
| 4 | 9.7907 | 0.033 | 1.78472 / 25.71 |  |
| 5 | -0.27 | 0.019 | 1.6425 / 58.37 |  |
| 6 | 0.6562 | 0.012 | air |  |
| 7 | -0.4096 | 0.019 | 1.63636 / 35.37 |  |
| 8 | 0.5871 | d8 | air |  |
| 9 | 0.9454 | 0.019 | 1.80518 / 25.43 |  |
| 10 | 0.3961 | 0.04 | 1.50137 / 56.4 |  |
| 11 | -0.4613 | 0.002 | air |  |
| 12 | 0.405 | 0.022 | 1.497 / 81.61 |  |
| 13 | 0.6706 | d13 | air |  |
| 14 | 0.8435 | 0.019 | 1.74 / 28.29 |  |
| 15 | 0.4287 | 0.019 | air |  |
| 16 | -0.3421 | 0.019 | 1.55671 / 58.68 |  |
| 17 | 0.3206 | 0.044 | 1.62004 / 36.25 |  |
| 18 | -0.5842 | 0.3 | air |  |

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
- The patent prints the focal lengths of the groups 2, 3 and 4 as -0.299, 0.54 and -0.821 times that
  of group 1. The table gives the same.
- The table was read by an AI from the text of the patent and traced before it was taken.
