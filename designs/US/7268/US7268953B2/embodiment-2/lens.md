# Water immersion microscope objective, 40x, NA 1.1

- lens: US7268953B2/embodiment-2
- source: US7268953B2
- example: Embodiment 2, in text.md
- type: microscope objective
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.114
- numerical_aperture: 1.1
- wavelength_um: 0.54607
- reading: AI

## Description

A microscope objective by Carl Zeiss Microimaging GmbH from the patent "Apochromatically corrected
microscope objective". It is corrected for all colors from the ultraviolet (365 nm) to the near
infrared (850 nm), has a large field, and works through water and a cover glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.07 nm), and the Abbe number is the one of the e line.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture.
- Field: image heights up to 12.5.
- Image plane: the specimen at the rear face of the cover glass. The last thickness is calculated,
  the paraxial focus in the cover glass.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.541 | 2.51 | 1.65803 / 39.4 | patent surface 22 |
| 2 | 12.6822 | 1.05 | 1.62247 / 63.2 | patent surface 21 |
| 3 | 4.468 | 4.494 | air | patent surface 20 |
| 4 | -4.598 | 2.03 | 1.61664 / 44.3 | patent surface 19 |
| 5 | 18.836 | 5.37 | 1.48794 / 84.1 | patent surface 18 |
| 6 | -7.829 | 0.123 | air | patent surface 17 |
| 7 | 60.4312 | 3.9 | 1.43985 / 94.5 | patent surface 16 |
| 8 | -11.141 | 0.166 | air | patent surface 15 |
| 9 | 40.0981 | 4.2 | 1.43985 / 94.5 | patent surface 14 |
| 10 | -8.913 | 0.95 | 1.73739 / 51.2 | patent surface 13 |
| 11 | 11.965 | 4 | 1.43985 / 94.5 | patent surface 12 |
| 12 | -23.207 | 0.067 | air | patent surface 11 |
| 13 | 15.2898 | 4 | 1.43985 / 94.5 | patent surface 10 |
| 14 | -21.9103 | 0.95 | 1.64132 / 42.2 | patent surface 9 |
| 15 | 10.745 | 6 | 1.53430 / 48.6 | patent surface 8 |
| 16 | -13.046 | 0.16 | air | patent surface 7 |
| 17 | 6.778 | 2.8 | 1.48794 / 84.1 | patent surface 6 |
| 18 | 15.732 | 0.06 | air | patent surface 5 |
| 19 | 3.813 | 3.7 | 1.88815 / 40.5 | patent surface 4 |
| 20 | 1.06 | 0.86 | 1.46008 / 67.7 | patent surface 3 |
| 21 | infinity | 0.62 | 1.3341 | patent surface 2 |
| 22 | infinity | 0.173291 | 1.5255 | water, patent surface 1 |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| wd | working distance, largest, without the cover glass |  | 0.62 | mm | 0.01 | printed | text of embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is the one of the tube lens of the patent (164.55, calculated) divided by the
  printed magnification of 40; the table gives the same within 0.6 %.
- The patent prints neither water nor cover glass as a table. Water with an index of 1.3341 and
  glass with 1.5255 are taken. With them the paraxial focus lies 0.17 mm deep in the glass, the
  usual thickness of a cover glass, so the whole table is right.
- With the tube lens of the patent the magnification is 40.2 and the light on the axis meets within
  0.2 waves at full aperture.
- The tube lens stands 96.378 behind the objective.
- The table was read by an AI from the text of the patent and traced before it was taken.
