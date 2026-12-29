# Microscope objective, 7 elements, 5.04 mm

- lens: US2206155A/example-1
- source: US2206155A
- example: Example 1 (the only one), page 3 of the PDF
- type: microscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.04
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective from the patent "Microscope objective". It has 7 elements with spherical
surfaces only. The focal length is 5.04 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign: surface 1 here is surface 12 of the patent.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.3 | 3.6 | 1.5163 / 64 | element 1 |
| 2 | -5.4 | 0.7 | air |  |
| 3 | 9.7 | 3 | 1.516 / 56.8 | element 2 |
| 4 | -5.9 | 1 | 1.6477 / 33.9 | element 3 |
| 5 | 40 | 10.9 | air |  |
| 6 | 7.2 | 1.8 | 1.4645 / 65.7 | element 4 |
| 7 | -16.3 | 1.05 | 1.7174 / 29.5 | element 5 |
| 8 | -695 | 0.2 | air |  |
| 9 | 4 | 1.1 | 1.5163 / 64 | element 6 |
| 10 | 17.6 | 0.05 | air |  |
| 11 | 2.11 | 1.5 | 1.5264 / 60.1 | element 7 |
| 12 | 1.86 | 1.3823 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.04 | mm | 0.0202 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02206155-1.zmx` from the page [microscopes](https://www.lens-designs.com/microscopes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 5.0795. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- The text prints the radius of surface 4 with the other sign. With the sign used here, which is
  that of the Zemax file, the printed focal length follows.
- **Doubtful values:** the table gives other values than these: `f` (calculated 5.07954). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
