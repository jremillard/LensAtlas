# Microscope objective, 12 elements, 1 mm

- lens: US4666256A/embodiment-1
- source: US4666256A
- example: Embodiment 1 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by Nippon Kogaku K. K. from the patent "Microscope objective lens". It has 12
elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign: surface 1 here is surface 18 of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.4.
- Field: image heights up to 0.0559.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.8671 | 0.758 | 1.72825 / 28.3 | element 1 |
| 2 | -1.7331 | 1.082 | 1.713 / 54 | element 2 |
| 3 | 1.4057 | 2.975 | air |  |
| 4 | -3.0702 | 0.9475 | 1.713 / 54 | element 3 |
| 5 | -1.5694 | 0.2274 | 1.71736 / 29.5 | element 4 |
| 6 | 142.5109 | 0.9664 | 1.49782 / 82.3 | element 5 |
| 7 | -2.5017 | 1.137 | air |  |
| 8 | 15.9184 | 0.3411 | 1.62041 / 60.3 | element 6 |
| 9 | 2.8716 | 1.8191 | 1.43388 / 95.6 | element 7 |
| 10 | -2.8716 | 0.2842 | 1.6968 / 55.6 | element 8 |
| 11 | -6.5565 | 1.857 | air |  |
| 12 | 6.4804 | 2.0465 | 1.43388 / 95.6 | element 9 |
| 13 | -3.6523 | 0.5685 | 1.75692 / 31.7 | element 10 |
| 14 | -5.6203 | 0.0379 | air |  |
| 15 | 4.5072 | 0.8527 | 1.49782 / 82.3 | element 11 |
| 16 | -24.7522 | 0.0758 | air |  |
| 17 | 1.9995 | 0.9475 | 1.713 / 54 | element 12 |
| 18 | 2.831 | 1.6683 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US04666256-1.zmx` from the page
  [microscopes](https://www.lens-designs.com/microscopes) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- Aperture: the plots of the patent are labelled with a numerical aperture of 0.7.
- Field: the plots of the patent are labelled up to an image height of 9. It is divided by the
  magnification of 61 and by the focal length of 2.64 mm, because the table is scaled to a focal
  length of 1.
