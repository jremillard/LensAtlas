# Microscope objective with correction for the cover glass, 12.1 mm

- lens: US11262567B2/table-1
- source: US11262567B2
- example: Table 1 in text.md, Fig. 1
- type: microscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- numerical_aperture: 0.4
- wavelength_um: 0.54607
- reading: AI

## Description

A dry microscope objective by Leica Microsystems, from the patent "Correction objective for a
microscope". One group is moved to correct the spherical aberration that comes with cover glasses of
another thickness; it works at a magnification near -1, so that the focus hardly moves.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use a numerical aperture of 0.4
  at the specimen for drawings.
- Field: not given in the text.
- Image plane: the specimen at the back of the cover glass.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.515 | 2.77 | 1.65391 / 55.6 |  |
| 2 | 25.334 | 1.83 | air |  |
| 3 | 11.804 | 3.54 | 1.48914 / 70.2 |  |
| 4 | 7.146 | 5.89 | air |  |
| 5 | -11.887 | 1.7 | 1.64133 / 42.2 |  |
| 6 | 18.193 | 2.96 | 1.59447 / 68.0 |  |
| 7 | -23.772 | 3.61 | air |  |
| 8 | 18.529 | 6 | 1.43985 / 94.5 |  |
| 9 | -11.478 | 4 | 1.64133 / 42.2 |  |
| 10 | 15.337 | 5.49 | 1.43985 / 94.5 |  |
| 11 | -16.401 | 0.5 | air |  |
| 12 | 14.204 | 3.17 | 1.53019 / 76.6 |  |
| 13 | -47.13 | 0.2 | air |  |
| 14 | 7.791 | 7.28 | 1.88815 / 40.5 |  |
| 15 | 4.51 | 1.8959 | air |  |
| 16 | infinity | 1 | 1.51872 / 64.0 | cover glass |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the front of the cover glass, in glass |  | 1 | mm | 0.012 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The surfaces are listed from the side of the camera to the specimen, against the order of the
  patent: light from far away is brought together in the specimen.
- The two spaces that change are not printed one by one, only their sum of 4.11 mm. They are chosen
  here as 0.50 and 3.61: with them the light on the axis meets within 0.001 waves up to a numerical
  aperture of 0.5 behind the printed cover glass of 1 mm.
- For every position of the group the paraxial focus stays within 0.008 mm of the back of the cover
  glass, as the patent says.
- **Doubtful values:** `bf` is printed 1.0, calculated 1.0067; the focus lies 0.007 mm behind the
  cover glass.
- The patent prints neither focal length nor numerical aperture. The calculated focal length is
  12.12 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
