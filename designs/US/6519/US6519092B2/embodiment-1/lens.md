# Microscope objective, 16 elements, 3.33 mm

- lens: US6519092B2/embodiment-1
- source: US6519092B2
- example: Embodiment 1 in text.md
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

A microscope objective by Nikon Corporation from the patent "Immersion microscope objective lens".
It has 16 elements with spherical surfaces only. The focal length is 3.33 mm.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 9.324.
- Field: image heights up to 0.2083.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.172 | 3 | 1.80518 / 25.46 | element 1 |
| 2 | 204.674 | 2.6 | 1.8044 / 39.59 | element 2 |
| 3 | 4.801 | 3.4 | air |  |
| 4 | -4.823 | 5 | 1.8044 / 39.59 | element 3 |
| 5 | 238.404 | 5.2 | 1.56907 / 71.3 | element 4 |
| 6 | -8.784 | 0.15 | air |  |
| 7 | -25.246 | 1 | 1.52682 / 51.35 | element 5 |
| 8 | 48.478 | 6.3 | 1.43385 / 95.25 | element 6 |
| 9 | -11.816 | 1.6 | 1.61266 / 44.41 | element 7 |
| 10 | -18.671 | 0.1 | air |  |
| 11 | 28.664 | 8 | 1.43385 / 95.25 | element 8 |
| 12 | -14.802 | 1.1 | 1.61266 / 44.41 | element 9 |
| 13 | -47.671 | 0.15 | air |  |
| 14 | 16.266 | 9.4 | 1.43385 / 95.25 | element 10 |
| 15 | -20.048 | 1 | 1.61266 / 44.41 | element 11 |
| 16 | 84.754 | 0.15 | air |  |
| 17 | 13.453 | 6.8 | 1.56907 / 71.3 | element 12 |
| 18 | -34.23 | 1 | 1.60342 / 38.03 | element 13 |
| 19 | 27.891 | 0.1 | air |  |
| 20 | 7.247 | 3.75 | 1.56907 / 71.3 | element 14 |
| 21 | 13.716 | 0.1 | air |  |
| 22 | 3.716 | 3.6 | 2.02204 / 29.06 | element 15 |
| 23 | 1.332 | 0.65 | 1.51823 / 58.9 | element 16 |
| 24 | infinity | 0.2107 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.0133 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US06519092-1.zmx` from the page
  [microscopes](https://www.lens-designs.com/microscopes) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The text prints the radius of surface 22 with the other sign. With the sign used here, which is
  that of the Zemax file, the printed focal length follows.
- Aperture: the patent prints a numerical aperture of 1.4.
- Field: half of the printed field number of 25, divided by the magnification of 60. It is the
  height at the specimen, where the lens is traced to.
