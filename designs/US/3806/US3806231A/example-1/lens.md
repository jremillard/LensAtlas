# Microscope objective, 9 elements, 5.46 mm

- lens: US3806231A/example-1
- source: US3806231A
- example: Example 1 (the only one), page 4 of the PDF
- type: microscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.46
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by Olympus Optical Company Limited from the patent "OBJECTIVE LENS SYSTEMS
HAVING A LARGE WORKING DISTANCE AND ADAPTED FOR USE IN MICROSCOPES". It has 9 elements with
spherical surfaces only. The focal length is 5.46 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign: surface 1 here is surface 16 of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 6.006.
- Field: image heights up to 0.375.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.61 | 1.24 | 1.48656 / 84.5 | element 1 |
| 2 | -12.91 | 0.16 | air |  |
| 3 | 4.52 | 2.7 | 1.618 / 63.4 | element 2 |
| 4 | 2.463 | 1.53 | air |  |
| 5 | -2.656 | 3.4 | 1.6727 / 32.1 | element 3 |
| 6 | 9.46 | 3.5 | 1.48656 / 84.5 | element 4 |
| 7 | -6.16 | 0.2 | air |  |
| 8 | 35.78 | 0.64 | 1.6134 / 43.8 | element 5 |
| 9 | 9.49 | 2.11 | 1.43389 / 95.2 | element 6 |
| 10 | -10.93 | 0.13 | air |  |
| 11 | 9.83 | 1.3 | 1.43389 / 95.2 | element 7 |
| 12 | -39.51 | 0.2 | air |  |
| 13 | 16.42 | 1.2 | 1.48656 / 84.5 | element 8 |
| 14 | -25.05 | 0.2 | air |  |
| 15 | 4.74 | 1.8 | 1.56384 / 60.7 | element 9 |
| 16 | 7.65 | 3.7465 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.46 | mm | 0.0218 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 4 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US03806231-1.zmx` from the page [microscopes](https://www.lens-designs.com/microscopes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 5.5144. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- **Doubtful values:** the table gives other values than these: `f` (calculated 5.51436). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- Field: the plots of the patent are labelled up to an image height of 15. Divided by the
  magnification of 40 it is the height at the specimen, where the lens is traced to.
- Aperture: the patent prints a numerical aperture of 0.55.
