# Afocal zoom lens for a microscope, magnification 0.36 to 3.08

- lens: US4666258A/embodiment-2
- source: US4666258A
- example: Embodiment 2, in text.md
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
| 1 | 0.027 | 1.046 | 0.086 |
| 2 | 0.503 | 0.104 | 0.553 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.7084 | 0.041 | 1.48749 / 70.2 |  |
| 2 | -0.4971 | 0.027 | 1.68893 / 31.1 |  |
| 3 | -1.08 | d3 | air |  |
| 4 | -1.2765 | 0.027 | 1.78472 / 25.7 |  |
| 5 | -0.3023 | 0.019 | 1.48749 / 70.2 |  |
| 6 | 0.6301 | 0.029 | air |  |
| 7 | -0.3473 | 0.019 | 1.62280 / 57.1 |  |
| 8 | 0.6646 | d8 | air |  |
| 9 | 0.5261 | 0.02 | 1.69895 / 30.1 |  |
| 10 | 0.2696 | 0.042 | 1.48749 / 70.2 |  |
| 11 | -0.5369 | 0.002 | air |  |
| 12 | 0.4993 | 0.02 | 1.48749 / 70.2 |  |
| 13 | 0.8153 | d13 | air |  |
| 14 | 1.0709 | 0.02 | 1.76182 / 26.5 |  |
| 15 | 0.3729 | 0.046 | air |  |
| 16 | -0.2144 | 0.02 | 1.57135 / 52.9 |  |
| 17 | 0.2915 | 0.048 | 1.61659 / 36.6 |  |
| 18 | -0.2814 | 0.3 | air |  |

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
- The patent prints the focal lengths of the groups 2, 3 and 4 as -0.286, 0.502 and -0.718 times
  that of group 1. The table gives the same.
- The table was read by an AI from the text of the patent and traced before it was taken.
