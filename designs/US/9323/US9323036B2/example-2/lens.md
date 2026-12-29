# Microscope objective, 16 elements, 1.8 mm

- lens: US9323036B2/example-2
- source: US9323036B2
- example: Example 2 in text.md
- type: microscope objective
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Immersion microscope objective and
microscope using the same". It has 16 elements with spherical surfaces only. The focal length is 1.8
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign: surface 1 here is surface 27 of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 6.12.
- Field: image heights up to 0.11.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.9978 | 3.126 | 1.738 / 32.26 | element 1 |
| 2 | -12.2963 | 1.01 | 1.6134 / 44.27 | element 2 |
| 3 | infinity | 2.2255 | air |  |
| 4 | -154.6515 | 0.8 | 1.6134 / 44.27 | element 3 |
| 5 | 3.4454 | 2.4057 | air |  |
| 6 | -2.5014 | 1.35 | 1.63775 / 42.41 | element 4 |
| 7 | 6.4368 | 4.1228 | 1.497 / 81.54 | element 5 |
| 8 | -4.783 | 0.2 | air |  |
| 9 | -10.3207 | 0.95 | 1.6134 / 44.27 | element 6 |
| 10 | 8.8933 | 4.023 | 1.497 / 81.54 | element 7 |
| 11 | -12.1854 | 0.2 | air |  |
| 12 | 15.9911 | 5.8915 | 1.43875 / 94.93 | element 8 |
| 13 | -7.0218 | 1.3 | 1.63775 / 42.41 | element 9 |
| 14 | -24.0333 | 0.55 | air |  |
| 15 | 10.6638 | 4.2321 | 1.43875 / 94.93 | element 10 |
| 16 | -84.3318 | 1.3 | 1.673 / 38.15 | element 11 |
| 17 | 7.7274 | 6.585 | 1.43875 / 94.93 | element 12 |
| 18 | -15.1688 | 0.5 | air |  |
| 19 | 7.7957 | 2.395 | 1.497 / 81.54 | element 13 |
| 20 | 11.736 | 0.2 | air |  |
| 21 | 5.6822 | 2.9694 | 1.883 / 40.76 | element 14 |
| 22 | 9.2878 | 0.2 | air |  |
| 23 | 2.2113 | 2 | 1.883 / 40.76 | element 15 |
| 24 | 3 | 0.6 | 1.788 / 47.37 | element 16 |
| 25 | infinity | 0.125 | 1.78036 / 19.07 |  |
| 26 | infinity | 0.15 | 1.788 / 47.37 |  |
| 27 | infinity | -0.0001 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US09323036-2.zmx` from the page [microscopes](https://www.lens-designs.com/microscopes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d9 = 0.5, 0.59456; d13 = 0.55, 0.45544.
- Aperture: the patent prints a numerical aperture of 1.7.
- Field: the plots of the patent are labelled up to an image height of 11, at a magnification of
  100, and the light is traced backwards here.
