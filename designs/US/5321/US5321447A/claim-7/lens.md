# Erecting relay lens for looking into the eye with a surgical microscope

- lens: US5321447A/claim-7
- source: US5321447A
- example: Table of claim 7, in text.md
- type: microscope relay lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- wavelength_um: 0.546
- reading: AI

## Description

A relay lens by Carl Zeiss for an attachment of surgical microscopes. A lens in front of the eye
makes an upside down picture of the retina. This system of two field lenses and three lenses between
them turns the picture upright at its natural size and also swaps the two light paths of the stereo
microscope.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546 nm, and the Abbe number is the one of the e line.

## System

- Object at a distance of 20 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.9911 | 1.696 | 1.68637 / 44.2 |  |
| 2 | -18.9821 | 0.848 | 1.81265 / 25.2 |  |
| 3 | -59.2871 | 32.07 | air |  |
| 4 | 7.9988 | 2.5 | 1.80730 / 46.1 |  |
| 5 | -106.227 | 2.62 | air |  |
| 6 | -9.5154 | 0.6 | 1.81265 / 25.2 |  |
| 7 | 7.7269 | 4.94 | air |  |
| 8 | -148.778 | 2.5 | 1.80730 / 46.1 |  |
| 9 | -11.5635 | 28.49 | air |  |
| 10 | 86.8223 | 0.848 | 1.81265 / 25.2 |  |
| 11 | 17.1339 | 1.696 | 1.68637 / 44.2 |  |
| 12 | -28.2267 | 1.194867 | air |  |

Materials are index at 546 nm / Abbe number of the e line.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f3_over_f1 | focal length of surfaces 8 to 9 divided by that of surfaces 4 to 5 |  | 1.66 |  | 0.01 | printed | claim 7 |
| f2_over_f1 | focal length of surfaces 6 to 7 divided by that of surfaces 4 to 5, without sign |  | 0.56 |  | 0.006 | printed | claim 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: not printed. 20 mm is a choice. The system is afocal and has the magnification
  -1.000 for every distance; the object and the image are always 21.19 mm together away from the
  outer surfaces.
- The surface to the microscope and the surface to the eye are not named in the table. Lens A2 is
  listed first.
- Magnification: not printed. It follows from the table to four digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
