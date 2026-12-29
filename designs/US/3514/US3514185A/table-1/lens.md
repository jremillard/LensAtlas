# Microscope objective, 9 elements, 8.142 mm

- lens: US3514185A/table-1
- source: US3514185A
- example: Table 1, page 3 of the PDF
- type: microscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.142
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective from the patent "MICROSCOPE OBJECTIVE OF HIGH RESOLVING POWER". It has 9
elements with spherical surfaces only. The focal length is 8.142 mm.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 6.514.
- Field: image heights up to 0.5.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.4213 | 2.89 | 1.79631 / 40.9 | element 1 |
| 2 | -33.6828 | 1.47 | air |  |
| 3 | -12.2654 | 1.3 | 1.7495 / 35 | element 2 |
| 4 | 8.1872 | 2.9 | air |  |
| 5 | -8.9307 | 2.42 | 1.80518 / 25.5 | element 3 |
| 6 | 35.9346 | 0.41 | air |  |
| 7 | -86.5722 | 1.99 | 1.713 / 53.9 | element 4 |
| 8 | -10.65 | 0.05 | air |  |
| 9 | 21.8695 | 1.29 | 1.80518 / 25.5 | element 5 |
| 10 | 10.4 | 2.76 | 1.79668 / 45.3 | element 6 |
| 11 | -25.7478 | 0.64 | air |  |
| 12 | 13.5484 | 3.5 | 1.713 / 53.9 | element 7 |
| 13 | -464.2827 | 0.69 | air |  |
| 14 | 8.6654 | 2.17 | 1.43386 / 94.9 | element 8 |
| 15 | -11.0132 | 1.15 | 1.44628 / 67.2 | element 9 |
| 16 | 46.9514 | 4.6078 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.1417 | mm | 0.0326 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US03514185-1.zmx` from the page [microscopes](https://www.lens-designs.com/microscopes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- Field: the plots of the patent are labelled up to an image height of 10. Divided by the
  magnification of 20 it is the height at the specimen, where the lens is traced to.
- Aperture: the patent prints a numerical aperture of 0.4.
