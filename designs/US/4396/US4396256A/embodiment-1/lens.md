# Camera lens, 7 elements, 1 mm, f/1.4

- lens: US4396256A/embodiment-1
- source: US4396256A
- example: Embodiment 1, page 8 of the PDF
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.4
- half_field_deg: 14.25
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Large aperture ratio, long focus lens". It has
7 elements with spherical surfaces only. The focal length is 1 mm at f/1.4, with a half field of
14.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 7. The lens table prints only the whole space. The Zemax file has the
  stop 0.1388 behind surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.7816 | 0.0882 | 1.77279 / 49.4 | element 1 |
| 2 | 4.0776 | 0.0176 | air |  |
| 3 | 0.4368 | 0.1141 | 1.6968 / 55.6 | element 2 |
| 4 | 1.1353 | 0.0176 | air |  |
| 5 | 1.968 | 0.0765 | 1.7847 / 26.1 | element 3 |
| 6 | -1.4118 | 0.0329 | 1.7552 / 27.5 | element 4 |
| 7 | 0.2781 | 0.2294 | air |  |
| 8 | -0.3695 | 0.0176 | 1.58144 / 40.8 | element 5 |
| 9 | 0.9389 | 0.1024 | 1.74443 / 49.4 | element 6 |
| 10 | -0.4683 | 0.0047 | air |  |
| 11 | 1.2471 | 0.0565 | 1.74443 / 49.4 | element 7 |
| 12 | -3.793 | 0.5015 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 0.5015 | mm | 0.006 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 8 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US004396256_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
