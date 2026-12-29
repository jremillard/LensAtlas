# Microscope objective, 9 elements, 1.82 mm

- lens: US3659923A/example-1
- source: US3659923A
- example: Example 1, page 3 of the PDF
- type: microscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.82
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by American Optical Corporation from the patent "SIX COMPONENT 100X
MICROSCOPE OBJECTIVE". It has 9 elements with spherical surfaces only. The focal length is 1.82 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign: surface 1 here is surface 15 of the patent.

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
| 1 | -8.616 | 1.807 | 1.61328 / 44.3 | element 1 |
| 2 | 5.45 | 2.134 | 1.75496 / 27.58 | element 2 |
| 3 | infinity | 13.289 | air |  |
| 4 | -72.3 | 5.346 | 1.48651 / 84.47 | element 3 |
| 5 | -5.229 | 1.2 | 1.80491 / 25.43 | element 4 |
| 6 | -14.18 | 0.05 | air |  |
| 7 | 9.862 | 5.19 | 1.48651 / 84.47 | element 5 |
| 8 | -7.981 | 1.2 | 1.80491 / 25.43 | element 6 |
| 9 | -13.14 | 0.3 | air |  |
| 10 | 8.166 | 1.98 | 1.6055 / 43.93 | element 7 |
| 11 | 13.14 | 0.02 | air |  |
| 12 | 3.678 | 1.85 | 1.6055 / 43.93 | element 8 |
| 13 | 5.277 | 0.02 | air |  |
| 14 | 2.155 | 2.75 | 1.517 / 64.5 | element 9 |
| 15 | infinity | 0.2043 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.82 | mm | 0.00728 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US03659923-1.zmx` from the page [microscopes](https://www.lens-designs.com/microscopes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
