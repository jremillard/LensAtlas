# Water immersion microscope objective, 40x, NA 1.2

- lens: US7268953B2/embodiment-1
- source: US7268953B2
- example: Embodiment 1, in text.md
- type: microscope objective
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.111
- numerical_aperture: 1.2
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
| 1 | 6.2197 | 2.07 | 1.62408 / 36.1 | patent surface 22 |
| 2 | 10.82 | 0.92 | 1.62247 / 63.2 | patent surface 21 |
| 3 | 4.598 | 5.196 | air | patent surface 20 |
| 4 | -4.529 | 0.9 | 1.64132 / 42.2 | patent surface 19 |
| 5 | 17.151 | 5.95 | 1.53019 / 76.6 | patent surface 18 |
| 6 | -7.606 | 0.122 | air | patent surface 17 |
| 7 | 43.0888 | 5.1 | 1.45720 / 89.9 | patent surface 16 |
| 8 | -11.8839 | 0.16 | air | patent surface 15 |
| 9 | 25.2995 | 5.18 | 1.43985 / 94.5 | patent surface 14 |
| 10 | -8.7856 | 0.95 | 1.73739 / 51.2 | patent surface 13 |
| 11 | 12.496 | 3.15 | 1.43985 / 94.5 | patent surface 12 |
| 12 | -46.9796 | 0.06 | air | patent surface 11 |
| 13 | 15.8495 | 3.87 | 1.43985 / 94.5 | patent surface 10 |
| 14 | -18.566 | 0.95 | 1.64132 / 42.2 | patent surface 9 |
| 15 | 10.291 | 6.15 | 1.53430 / 48.6 | patent surface 8 |
| 16 | -11.965 | 0.16 | air | patent surface 7 |
| 17 | 5.957 | 2.8 | 1.53019 / 76.6 | patent surface 6 |
| 18 | 13.143 | 0.06 | air | patent surface 5 |
| 19 | 3.351 | 3.24 | 1.88815 / 40.5 | patent surface 4 |
| 20 | 0.892 | 0.82 | 1.46008 / 67.7 | patent surface 3 |
| 21 | infinity | 0.28 | 1.3341 | patent surface 2 |
| 22 | infinity | 0.1723238 | 1.5255 | water, patent surface 1 |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| wd | working distance, largest, without the cover glass |  | 0.28 | mm | 0.01 | printed | text of embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is the one of the tube lens of the patent (164.44, calculated) divided by the
  printed magnification of 40; the table gives the same within 0.6 %.
- The patent prints neither water nor cover glass as a table. Water with an index of 1.3341 and
  glass with 1.5255 are taken. With them the paraxial focus lies 0.17 mm deep in the glass, the
  usual thickness of a cover glass, so the whole table is right.
- With the tube lens of the patent the magnification is 40.2 and the light on the axis meets within
  0.5 waves at full aperture.
- The tube lens stands 126.8 behind the objective.
- The table was read by an AI from the text of the patent and traced before it was taken.
