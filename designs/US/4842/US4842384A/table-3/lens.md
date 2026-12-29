# Enlarging lens behind a telescope, 10.7 times

- lens: US4842384A/table-3
- source: US4842384A
- example: Table III, in text.md
- type: microscope relay lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1000
- magnification: -10.667
- wavelength_um: 0.54607
- reading: AI

## Description

A lens like a microscope objective of calcium fluoride and one glass, by Lockheed. It takes the
first picture of a large telescope and makes it 10.7 times larger. Five colors come to one focus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line (546.07 nm).

## System

- Object at a distance of 786.9 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.0667.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 672 | 68.4 | 1.65426 / 58.15 |  |
| 2 | 546.8 | 201.4 | air |  |
| 3 | 452.2 | 85.5 | 1.43500 / 95.06 |  |
| 4 | -1137.7 | 21.2 | air |  |
| 5 | 1936.4 | 68.4 | 1.65426 / 58.15 |  |
| 6 | 305.4 | 25.2 | air |  |
| 7 | 346.7 | 85.5 | 1.43500 / 95.06 |  |
| 8 | -1216.2 | 11494.34 | air |  |

Materials are index / Abbe number at the e line. In the patent they are calcium fluoride and the
glass LAC7 of Hoya.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1000 | mm | 4 | printed | definition of f in Table III |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: its distance is not printed. It is calculated from the printed magnification.
- The table is printed in units of the focal length f. Here f is 1000 mm.
- Magnification: 80 / 7.5, the printed F-numbers of the second and the first image. Table I gives
  almost the same object distance (788).
- Aperture: half of 1 / 7.5, the F-number of the first image.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
