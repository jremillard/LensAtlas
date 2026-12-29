# Microscope objective, 15 elements, 3.33 mm

- lens: US7046451B2/example-1
- source: US7046451B2
- example: Example 1 in text.md
- type: microscope objective
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.33
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by Nikon Corporation from the patent "Immersion microscope objective lens".
It has 15 elements with spherical surfaces only. The focal length is 3.33 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign: surface 1 here is surface 23 of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 9.99.
- Field: image heights up to 0.1833.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.342 | 3.4 | 1.84666 / 23.8 | element 1 |
| 2 | -20.8 | 1 | 1.7725 / 49.6 | element 2 |
| 3 | 6.584 | 4.45 | air |  |
| 4 | -5.9 | 2.65 | 1.804 / 46.6 | element 3 |
| 5 | 48.082 | 6.1 | 1.603 / 65.4 | element 4 |
| 6 | -9.002 | 0.15 | air |  |
| 7 | -21.365 | 1 | 1.65412 / 39.7 | element 5 |
| 8 | 129.879 | 4.1 | 1.43385 / 95.2 | element 6 |
| 9 | -17 | 0.89 | air |  |
| 10 | 103.612 | 5.6 | 1.43385 / 95.2 | element 7 |
| 11 | -16.2 | 1 | 1.65412 / 39.7 | element 8 |
| 12 | -34.108 | 0.15 | air |  |
| 13 | 17.778 | 10.4 | 1.43385 / 95.2 | element 9 |
| 14 | -17 | 1 | 1.72047 / 34.7 | element 10 |
| 15 | -331.735 | 0.15 | air |  |
| 16 | 15.9 | 11 | 1.56907 / 71.3 | element 11 |
| 17 | -16.326 | 1 | 1.62004 / 36.3 | element 12 |
| 18 | 38.045 | 0.15 | air |  |
| 19 | 8.761 | 5 | 1.5924 / 68.3 | element 13 |
| 20 | 23.274 | 0.1 | air |  |
| 21 | 3.827 | 3.85 | 2.0033 / 28.3 | element 14 |
| 22 | 2.243 | 0.75 | 1.51823 / 58.9 | element 15 |
| 23 | infinity | 0.1996 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.0133 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US07046451-1.zmx` from the page
  [microscopes](https://www.lens-designs.com/microscopes) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- Aperture: the patent prints a numerical aperture of 1.5.
- Field: the plots of the patent are labelled up to an image height of 11. Divided by the
  magnification of 60 it is the height at the specimen, where the lens is traced to.
