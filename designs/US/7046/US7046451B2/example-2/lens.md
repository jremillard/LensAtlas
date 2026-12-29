# Microscope objective, 17 elements, 2 mm

- lens: US7046451B2/example-2
- source: US7046451B2
- example: Example 2 in text.md
- type: microscope objective
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by Nikon Corporation from the patent "Immersion microscope objective lens".
It has 17 elements with spherical surfaces only. The focal length is 2 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign: surface 1 here is surface 25 of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 6.
- Field: image heights up to 0.11.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.282 | 3.3 | 1.84666 / 23.8 | element 1 |
| 2 | -8.775 | 2 | 1.755 / 52.3 | element 2 |
| 3 | 4.235 | 3 | air |  |
| 4 | -4.005 | 2.5 | 1.7725 / 49.6 | element 3 |
| 5 | 33.082 | 5 | 1.49782 / 82.5 | element 4 |
| 6 | -6.568 | 0.2 | air |  |
| 7 | -19.497 | 0.9 | 1.60311 / 60.6 | element 5 |
| 8 | 23.203 | 6 | 1.43385 / 95.2 | element 6 |
| 9 | -8.972 | 1.2 | 1.8044 / 39.6 | element 7 |
| 10 | -12.026 | 0.2 | air |  |
| 11 | 18.121 | 8.3 | 1.43385 / 95.2 | element 8 |
| 12 | -11.663 | 1 | 1.72047 / 34.7 | element 9 |
| 13 | -40.318 | 1.14 | air |  |
| 14 | 17.837 | 7.3 | 1.43385 / 95.2 | element 10 |
| 15 | -24.361 | 1 | 1.75692 / 31.6 | element 11 |
| 16 | 123.237 | 2.7 | 1.56907 / 71.3 | element 12 |
| 17 | -232.841 | 0.15 | air |  |
| 18 | 20.805 | 7.5 | 1.56907 / 71.3 | element 13 |
| 19 | -16.559 | 1 | 1.65412 / 39.7 | element 14 |
| 20 | -255.173 | 0.1 | air |  |
| 21 | 9.799 | 4.3 | 1.5924 / 68.3 | element 15 |
| 22 | 38.362 | 0.15 | air |  |
| 23 | 3.939 | 3.95 | 2.0033 / 28.3 | element 16 |
| 24 | 2.322 | 0.93 | 1.51742 / 52.3 | element 17 |
| 25 | infinity | 0.1976 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.051 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US07046451-2.zmx` from the page
  [microscopes](https://www.lens-designs.com/microscopes) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- Aperture: the patent prints a numerical aperture of 1.5.
- Field: the plots of the patent are labelled up to an image height of 11. Divided by the
  magnification of 100 it is the height at the specimen, where the lens is traced to.
