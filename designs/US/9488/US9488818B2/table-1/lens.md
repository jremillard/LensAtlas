# Microscope objective, 12 elements, 1.25 mm

- lens: US9488818B2/table-1
- source: US9488818B2
- example: Table 1 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.25
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: AI

## Description

A microscope objective by LEICA MICROSYSTEM CMS GMBH from the patent "Immersion objective for
microscopes and use thereof". It has 12 elements with spherical surfaces only. The focal length is
1.25 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign: surface 1 here is surface 20 of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 3.575.
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.4063 | 1.63 | 1.7231 / 29.28 | element 1 |
| 2 | -2.9981 | 3.02 | 1.48914 / 70.22 | element 2 |
| 3 | -7.5673 | 11.4 | air |  |
| 4 | -6.8144 | 1.2 | 1.71616 / 53.61 | element 3 |
| 5 | 49.9259 | 3.5 | 1.43985 / 94.49 | element 4 |
| 6 | -6.4431 | 2.6 | air |  |
| 7 | -219.3625 | 1.2 | 1.88815 / 40.52 | element 5 |
| 8 | 8.6799 | 3.5 | 1.43985 / 94.49 | element 6 |
| 9 | -15.8532 | 0.2 | air |  |
| 10 | 84.8967 | 1.2 | 1.64133 / 42.2 | element 7 |
| 11 | 8.964 | 4 | 1.59447 / 67.97 | element 8 |
| 12 | -35.6488 | 0.25 | air |  |
| 13 | 11.1549 | 6 | 1.57098 / 70.93 | element 9 |
| 14 | -9.6161 | 1.2 | 1.80811 / 46.32 | element 10 |
| 15 | -20.9134 | 0.2 | air |  |
| 16 | 7.7848 | 3.5 | 1.43985 / 94.49 | element 11 |
| 17 | -257.5265 | 0.2 | air |  |
| 18 | 2.453 | 3.15 | 1.57098 / 70.93 | element 12 |
| 19 | infinity | 0.53 | 1.62068 / 49.54 |  |
| 20 | infinity | 0.1772 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.25 | mm | 0.006 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US09488818-1.zmx` from the page
  [microscopes](https://www.lens-designs.com/microscopes) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- Aperture: the plots of the patent are labelled with a numerical aperture of 1.43.
