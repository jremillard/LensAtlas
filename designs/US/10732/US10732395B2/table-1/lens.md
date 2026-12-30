# Water immersion microscope objective with a moving group, 12.7 mm

- lens: US10732395B2/table-1
- source: US10732395B2
- example: Table 1 in text.md, Fig. 1, with water
- type: microscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- numerical_aperture: 0.6
- wavelength_um: 0.54607
- reading: AI

## Description

A microscope objective by Leica Microsystems for water and other liquids, from the patent "Immersion
objective lens for a microscope". The middle group can be moved along the axis, so that it takes
away the spherical aberration when the liquid or the specimen changes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use a numerical aperture of 0.6
  at the specimen for drawings.
- Field: not given in the text.
- Image plane: the specimen in water at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.243 | 3.88 | 1.62033 / 63.1 |  |
| 2 | 71.86 | 0.58 | air |  |
| 3 | 17.423 | 3.36 | 1.51872 / 64.0 |  |
| 4 | 7.003 | 6.15 | air |  |
| 5 | -8.036 | 2.91 | 1.64133 / 42.2 |  |
| 6 | 16.302 | 4.74 | 1.53019 / 76.6 |  |
| 7 | -10.949 | 0.8 | air |  |
| 8 | 37.343 | 4.15 | 1.49845 / 81.1 |  |
| 9 | -11.192 | 1.52 | 1.64133 / 42.2 |  |
| 10 | -35.351 | 6.53 | air |  |
| 11 | 58.839 | 2.7 | 1.59447 / 68.2 |  |
| 12 | -21.326 | 0.83 | air |  |
| 13 | 10.146 | 9.38 | 1.80811 / 46.3 |  |
| 14 | 4.02 | 0.86 | 1.46008 / 67.7 | cemented |
| 15 | infinity | 2.5558 | 1.33447 / 55.8 | water in front of the objective |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table, in water |  | 2.5558 | mm | 0.003 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The surfaces are listed from the side of the camera to the specimen, against the order of the
  patent: light from far away is brought together in the specimen.
- The patent prints neither focal length nor numerical aperture. The calculated focal length is
  12.66 mm. The light on the axis meets within 0.05 waves up to a numerical aperture of 0.6, within
  0.5 waves at 0.7; the printed distance to the specimen follows to 0.0002 mm.
- For glycerin as the liquid the patent prints V1 = 5.81 and V2 = 1.52 (here surfaces 10 and 7) in
  place of 6.53 and 0.80, but not the distance to the specimen.
- The table was read by an AI from the text of the patent and traced before it was taken.
