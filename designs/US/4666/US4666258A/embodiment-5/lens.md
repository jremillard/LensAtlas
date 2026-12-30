# Afocal zoom lens for a microscope, magnification 0.36 to 3.07

- lens: US4666258A/embodiment-5
- source: US4666258A
- example: Embodiment 5, in text.md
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
| 1 | 0.039 | 1.197 | 0.049 |
| 2 | 0.594 | 0.07 | 0.622 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.925 | 0.037 | 1.48749 / 70.2 |  |
| 2 | -0.491 | 0.025 | 1.66446 / 35.7 |  |
| 3 | -1.0438 | d3 | air |  |
| 4 | -1.1582 | 0.028 | 1.69895 / 30.1 |  |
| 5 | -0.2321 | 0.016 | 1.6425 / 58.4 |  |
| 6 | 0.9213 | 0.019 | air |  |
| 7 | -0.6726 | 0.016 | 1.6425 / 58.4 |  |
| 8 | 1.1459 | d8 | air |  |
| 9 | 0.898 | 0.022 | 1.72825 / 28.5 |  |
| 10 | 0.4415 | 0.037 | 1.497 / 81.6 |  |
| 11 | -0.6773 | 0.003 | air |  |
| 12 | 0.8232 | 0.033 | 1.497 / 81.6 |  |
| 13 | 4.7356 | d13 | air |  |
| 14 | 2.2417 | 0.021 | 1.74 / 31.7 |  |
| 15 | 0.6773 | 0.029 | air |  |
| 16 | -0.3326 | 0.021 | 1.50847 / 60.8 |  |
| 17 | 0.3326 | 0.04 | 1.5927 / 35.3 |  |
| 18 | -0.6358 | 0.3 | air |  |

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
- The patent prints the focal lengths of the groups 2, 3 and 4 as -0.302, 0.53 and -0.781 times that
  of group 1. The table gives the same.
- The table was read by an AI from the text of the patent and traced before it was taken.
