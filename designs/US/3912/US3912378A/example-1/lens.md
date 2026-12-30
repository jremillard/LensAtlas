# Microscope objective, 10 elements, 1.753 mm

- lens: US3912378A/example-1
- source: US3912378A
- example: Example 1, page 5 of the PDF
- type: microscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.753
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Oil immersion apochromatic
microscope objective". It has 10 elements with spherical surfaces only. The focal length is 1.753
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign: surface 1 here is surface 15 of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.733.
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.239 | 1.47 | 1.56444 / 43.78 | element 1 |
| 2 | -7.328 | 0.98 | 1.45609 / 58.4 | element 2 |
| 3 | 7.852 | 2.29 | 1.57957 / 53.75 | element 3 |
| 4 | -6.435 | 0.62 | air |  |
| 5 | 6.645 | 0.5 | 1.6134 / 43.84 | element 4 |
| 6 | 3.518 | 2.75 | 1.43389 / 95.2 | element 5 |
| 7 | -4.68 | 0.5 | 1.6134 / 43.84 | element 6 |
| 8 | -59.153 | 0.32 | air |  |
| 9 | 3.2 | 2.57 | 1.43389 / 95.2 | element 7 |
| 10 | -4.75 | 0.51 | 1.58904 / 53.33 | element 8 |
| 11 | 180.954 | 0.13 | air |  |
| 12 | 1.415 | 0.98 | 1.43389 / 95.2 | element 9 |
| 13 | 2.249 | 0.025 | air |  |
| 14 | 0.785 | 0.82 | 1.52542 / 64.55 | element 10 |
| 15 | infinity | 0.1732 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.753 | mm | 0.00701 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 5 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US03912378-1.zmx` from the page [microscopes](https://www.lens-designs.com/microscopes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- **Doubtful values:** the table gives other values than these: `f` (calculated 1.76118). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- Aperture: the patent prints a numerical aperture of 1.35.
- Corrected on 2026-12-30: the Abbe number of surface 5 is 43.84, not 45.84. The patent prints
  45.84. The other lenses of this patent print 43.84 for the same index. The focus for blue and red
  light (486 and 656 nm) then differs by 0.046 % of the focal length instead of 0.068 %.
