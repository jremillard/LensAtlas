# Afocal zoom lens for a microscope, magnification 0.36 to 3.08

- lens: US4666258A/embodiment-7
- source: US4666258A
- example: Embodiment 7, in text.md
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
| 1 | 0.047 | 1.085 | 0.042 |
| 2 | 0.519 | 0.076 | 0.579 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.7291 | 0.041 | 1.497 / 81.61 |  |
| 2 | -0.4838 | 0.025 | 1.6445 / 40.8 |  |
| 3 | -1.2162 | d3 | air |  |
| 4 | -1.9285 | 0.028 | 1.7552 / 27.51 |  |
| 5 | -0.2816 | 0.019 | 1.641 / 56.93 |  |
| 6 | 0.7541 | 0.012 | air |  |
| 7 | -0.5231 | 0.019 | 1.63854 / 55.38 |  |
| 8 | 0.7167 | d8 | air |  |
| 9 | 0.7201 | 0.019 | 1.80518 / 25.43 |  |
| 10 | 0.3647 | 0.036 | 1.50137 / 56.4 |  |
| 11 | -0.537 | 0.002 | air |  |
| 12 | 0.4519 | 0.027 | 1.497 / 81.61 |  |
| 13 | 0.7508 | d13 | air |  |
| 14 | 1.2694 | 0.019 | 1.7552 / 27.51 |  |
| 15 | 0.4692 | 0.023 | air |  |
| 16 | -0.2983 | 0.019 | 1.57957 / 53.71 |  |
| 17 | 0.2983 | 0.044 | 1.61659 / 36.63 |  |
| 18 | -0.3977 | 0.3 | air |  |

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
