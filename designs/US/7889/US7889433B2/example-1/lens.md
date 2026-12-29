# Microscope objective, 16 elements, 3.33 mm

- lens: US7889433B2/example-1
- source: US7889433B2
- example: Example 1 in text.md
- type: microscope objective
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.33
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by Nikon Corporation from the patent "Immersion type microscope objective
lens". It has 16 elements with spherical surfaces only. The focal length is 3.33 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign: surface 1 here is surface 24 of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.325.
- Field: image heights up to 0.1833.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.761 | 3.7 | 1.57501 / 41.5 | element 1 |
| 2 | -36.446 | 4.4 | 1.603 / 65.4 | element 2 |
| 3 | 4.496 | 2.9 | air |  |
| 4 | -3.708 | 4.6 | 1.64 / 60.1 | element 3 |
| 5 | 28.987 | 5.9 | 1.49782 / 82.5 | element 4 |
| 6 | -7.409 | 0.2 | air |  |
| 7 | -46.225 | 1 | 1.816 / 46.6 | element 5 |
| 8 | 13.585 | 4.5 | 1.43385 / 95.2 | element 6 |
| 9 | -20.792 | 1.1 | 1.816 / 46.6 | element 7 |
| 10 | -27.985 | 0.6 | air |  |
| 11 | 26.536 | 6.9 | 1.43385 / 95.2 | element 8 |
| 12 | -11.17 | 1.2 | 1.755 / 52.3 | element 9 |
| 13 | -17.111 | 0.2 | air |  |
| 14 | 13.417 | 9.05 | 1.43385 / 95.2 | element 10 |
| 15 | -17.16 | 1 | 1.816 / 46.6 | element 11 |
| 16 | 636.078 | 0.2 | air |  |
| 17 | 11.96 | 8.85 | 1.49782 / 82.5 | element 12 |
| 18 | -13.457 | 1 | 1.51742 / 52.4 | element 13 |
| 19 | 63.897 | 0.15 | air |  |
| 20 | 6.681 | 2.75 | 1.5924 / 68.3 | element 14 |
| 21 | 12.431 | 0.1 | air |  |
| 22 | 2.921 | 2.82 | 1.83481 / 42.7 | element 15 |
| 23 | 1.051 | 0.63 | 1.4585 / 67.8 | element 16 |
| 24 | 10 | 0.3026 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.0133 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US07889433-2.ZMX` from the page
  [microscopes](https://www.lens-designs.com/microscopes) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 3.3663. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- **Doubtful values:** the table gives other values than these: `f` (calculated 3.36626). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- Field: the text prints an image height of 11, at a magnification of 60, and the light is traced
  backwards here.
- Aperture: the patent prints a numerical aperture of 1.25.
