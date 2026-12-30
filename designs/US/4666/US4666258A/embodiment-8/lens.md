# Afocal zoom lens for a microscope, magnification 0.36 to 3.08

- lens: US4666258A/embodiment-8
- source: US4666258A
- example: Embodiment 8, in text.md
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
| 1 | 0.038 | 1.1473 | 0.035 |
| 2 | 0.571 | 0.067 | 0.582 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.9057 | 0.036 | 1.497 / 81.61 |  |
| 2 | -0.4744 | 0.024 | 1.66755 / 41.93 |  |
| 3 | -1.0323 | d3 | air |  |
| 4 | -1.1039 | 0.027 | 1.69895 / 30.12 |  |
| 5 | -0.223 | 0.015 | 1.6425 |  |
| 6 | 0.9072 | 0.018 | air |  |
| 7 | -0.6354 | 0.015 | 1.6425 / 58.37 |  |
| 8 | 1.1111 | d8 | air |  |
| 9 | 0.8719 | 0.022 | 1.72825 / 28.46 |  |
| 10 | 0.4221 | 0.036 | 1.497 / 81.61 |  |
| 11 | -0.6249 | 0.003 | air |  |
| 12 | 0.7691 | 0.032 | 1.497 / 81.61 |  |
| 13 | 3.3266 | d13 | air |  |
| 14 | 2.2185 | 0.02 | 1.74 / 31.7 |  |
| 15 | 0.7277 | 0.028 | air |  |
| 16 | -0.3759 | 0.02 | 1.50847 / 60.83 |  |
| 17 | 0.3198 | 0.038 | 1.5927 / 35.29 |  |
| 18 | -0.8989 | 0.3 | air |  |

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
- The patent prints the focal lengths of the groups 2, 3 and 4 as -0.302, 0.53 and -0.782 times that
  of group 1. The table gives the same.
- The table was read by an AI from the text of the patent and traced before it was taken.
