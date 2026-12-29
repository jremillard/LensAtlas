# Microscope objective, 5 elements, 10.06 mm

- lens: US5889618A/table-2
- source: US5889618A
- example: Table 2 in text.md
- type: microscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.06
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Object lens for microscope". It has 5
elements with spherical surfaces only. The focal length is 10.06 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign: surface 1 here is surface 9 of the patent.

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
| 1 | -12.0001 | 1.5 | 1.52 / 58.9 | element 1 |
| 2 | -23.4773 | 10.8 | air |  |
| 3 | 30.758 | 2.8 | 1.52 / 70 | element 2 |
| 4 | -30.758 | 14.5 | air |  |
| 5 | 9.7082 | 4 | 1.5 / 82.5 | element 3 |
| 6 | -17.9332 | 2.85 | 1.86 / 23 | element 4 |
| 7 | 71.922 | 0.3 | air |  |
| 8 | 6.5101 | 5.45 | 1.75 / 52.3 | element 5 |
| 9 | 9.0018 | 2.6688 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.06 | mm | 0.0402 | printed | the lens table of Table 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05889618-1.zmx` from the page [microscopes](https://www.lens-designs.com/microscopes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The text prints the radius of surface 1 with the other sign. With the sign used here, which is
  that of the Zemax file, the printed focal length follows.
- **Doubtful values:** the table gives other values than these: `f` (calculated 10.0025). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
