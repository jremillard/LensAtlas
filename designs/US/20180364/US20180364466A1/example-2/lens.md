# Microscope objective, 11 elements, 3.628 mm

- lens: US20180364466A1/example-2
- source: US20180364466A1
- example: Example 2 in text.md
- type: microscope objective
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.628
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "OBJECTIVE". It has 11 elements with
spherical surfaces only. The focal length is 3.628 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign: surface 1 here is surface 17 of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.354.
- Field: image heights up to 0.18.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.0271 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | 5.4477 | 3.222 | 1.8081 / 22.76 | element 2 |
| 3 | infinity | 1.823 | air |  |
| 4 | -7.054 | 5.149 | 1.48749 / 70.23 | element 3 |
| 5 | 6.3486 | 6.27 | 1.497 / 81.54 | element 4 |
| 6 | -11.5352 | 0.3 | air |  |
| 7 | 38.588 | 1.3 | 1.65412 / 39.68 | element 5 |
| 8 | 9.2601 | 4.432 | 1.43875 / 94.93 | element 6 |
| 9 | -21.1726 | 0.3 | air |  |
| 10 | 16.0599 | 5.038 | 1.43875 / 94.93 | element 7 |
| 11 | -9.1992 | 1.4 | 1.762 / 40.1 | element 8 |
| 12 | infinity | 0.4 | air |  |
| 13 | 15.2733 | 1.5 | 1.56883 / 56.36 | element 9 |
| 14 | 8.5948 | 6.122 | 1.43875 / 94.93 | element 10 |
| 15 | -14.3452 | 0.4 | air |  |
| 16 | 8.338 | 3.941 | 1.816 / 46.62 | element 11 |
| 17 | 25.6575 | 5.5928 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.628 | mm | 0.0145 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20180364466-2.zmx` from the page [microscopes](https://www.lens-designs.com/microscopes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `f` (calculated 3.59959). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- The patent prints the indices for the h line (404.7 nm) only. The indices here are those of the
  glasses at the d line, not printed ones. The patent prints a working distance of 5.593, the same
  as the last thickness here.
- Field: the patent prints this height on the specimen, which is the image here.
- Aperture: the patent prints a numerical aperture of 0.6.
