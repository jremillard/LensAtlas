# Petzval lens for the picture of a large telescope, F/7.5

- lens: US4842384A/table-2
- source: US4842384A
- example: Table II, in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1000
- f_number: 7.5
- wavelength_um: 0.54607
- reading: AI

## Description

A lens of six elements made of calcium fluoride and one glass, by Lockheed. Five colors come to one
focus. It is meant to make the first picture behind two parabolic mirrors that only narrow the beam
of a telescope with a focal length of up to 100 m, but it also works alone.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line (546.07 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 693 | 24 | 1.43500 / 95.06 |  |
| 2 | -770.6 | 3.9 | air |  |
| 3 | -740.9 | 13.3 | 1.65426 / 58.15 |  |
| 4 | -9322.3 | 1025.5 | air |  |
| 5 | 216.7 | 21.3 | 1.43500 / 95.06 |  |
| 6 | -462.2 | 4.1 | air |  |
| 7 | -860.8 | 12 | 1.65426 / 58.15 |  |
| 8 | 912.4 | 210 | air |  |
| 9 | -103.1 | 8 | 1.65426 / 58.15 |  |
| 10 | -124.1 | 275.6024 | air |  |

Materials are index / Abbe number at the e line. In the patent they are calcium fluoride and the
glass LAC7 of Hoya.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1000 | mm | 4 | printed | definition of f in Table II |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is printed in units of the focal length f. Here f is 1000 mm.
- F-number: 7.5 is printed for the mirrors together with this lens.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
