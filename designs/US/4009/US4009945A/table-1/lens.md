# Microscope objective, 9 elements, 3.107 mm

- lens: US4009945A/table-1
- source: US4009945A
- example: Table 1 in text.md
- type: microscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.107
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A microscope objective from the patent "Microscope objective". It has 9 elements with spherical
surfaces only. The focal length is 3.107 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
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
| 1 | 23.79 | 3.5 | 1.53604 / 51.4 | element 1 |
| 2 | -8.024 | 1 | 1.59167 / 52.9 | element 2 |
| 3 | infinity | 7.3 | air |  |
| 4 | -80.49 | 1 | 1.51 / 60.9 | element 3 |
| 5 | 11.077 | 16 | air |  |
| 6 | 13.164 | 3.2 | 1.48772 / 81.6 | element 4 |
| 7 | -5.54 | 1 | 1.61771 / 50.8 | element 5 |
| 8 | -64.735 | 2.1 | air |  |
| 9 | 6.3 | 4.15 | 1.48772 / 81.6 | element 6 |
| 10 | -5.95 | 1 | 1.67764 / 32 | element 7 |
| 11 | 319.38 | 0.4 | air |  |
| 12 | 3.701 | 1.92 | 1.48772 / 81.6 | element 8 |
| 13 | 14.79 | 0.1 | air |  |
| 14 | 1.885 | 2.26 | 1.694 / 54.6 | element 9 |
| 15 | 1.14 | 0.3337 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.1065 | mm | 0.0124 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04009945-1.zmx` from the page [microscopes](https://www.lens-designs.com/microscopes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The patent prints a working distance of 0.3337, the same as the last thickness here.
