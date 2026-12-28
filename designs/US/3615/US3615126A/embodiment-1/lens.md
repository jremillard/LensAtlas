# Camera lens, 4 elements, 1 mm, f/2.8

- lens: US3615126A/embodiment-1
- source: US3615126A
- example: Embodiment 1, page 9 of the PDF
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "PHOTOGRAPHIC OBJECTIVE WITH A REAR STOP". It has 4 elements with
spherical surfaces only. The focal length is 1 mm at f/2.8, with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.3308 | 0.1 | 1.8042 / 46.6 | element 1 |
| 2 | 0.9499 | 0.027 | air |  |
| 3 | -2.8539 | 0.045 | 1.7569 / 31.7 | element 2 |
| 4 | 0.3074 | 0.042 | air |  |
| 5 | 1.2015 | 0.025 | 1.72825 / 28.3 | element 3 |
| 6 | 0.3308 | 0.1 | 1.8306 / 36.5 | element 4 |
| 7 | -0.9269 | 0.7658 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 0.7658 | mm | 0.006 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 9 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US003615126_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 0.790298). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- The text puts the stop 0.058 behind the last surface.
