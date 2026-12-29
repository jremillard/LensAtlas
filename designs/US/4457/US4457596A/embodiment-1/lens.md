# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US4457596A/embodiment-1
- source: US4457596A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 31.15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Behind diaphragm lens". It has 5 elements with
spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of 31.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.974 | 5.725 | 1.713 / 54 | element 1 |
| 2 | 46.733 | 0.5725 | air |  |
| 3 | 38.655 | 5.1525 | 1.77279 / 49.4 | element 2 |
| 4 | 72.381 | 2.4331 | air |  |
| 5 | -264.361 | 2.5762 | 1.68893 / 31.1 | element 3 |
| 6 | 28.17 | 4.2937 | air |  |
| 7 | 83.665 | 8.5875 | 1.77279 / 49.4 | element 4 |
| 8 | -31.587 | 2.29 | 1.62041 / 60.4 | element 5 |
| 9 | -192.429 | 76.3 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 76.3 | mm | 0.305 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004457596_Example01_Tale33.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 1: 5.725 here, 5.72566 there;
  thickness of surface 2: 0.5725 here, 0.571423 there; thickness of surface 3: 5.1525 here, 5.15138
  there; thickness of surface 4: 2.4331 here, 2.43426 there; thickness of surface 5: 2.5762 here,
  2.57712 there; thickness of surface 6: 4.2937 here, 4.29425 there; thickness of surface 7: 8.5875
  here, 8.58849 there; thickness of surface 8: 2.29 here, 2.29141 there.
- The Zemax file is 0.35 times as large as the lens in the patent.
- Stop: the drawing shows it close behind the last lens, but the patent does not print its
  distance.
