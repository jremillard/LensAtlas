# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US4493536A/embodiment-1
- source: US4493536A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Inverted telephoto type lens
system". It has 5 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a
half field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 4. The lens table prints only the whole space. The Zemax file has the
  stop 7.307 behind surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 155.59 | 5.99 | 1.78831 / 47.32 | element 1 |
| 2 | 64.39 | 76.21 | air |  |
| 3 | 108.09 | 28.05 | 1.805 / 44.53 | element 2 |
| 4 | -220 | 29.02 | air |  |
| 5 | -61.66 | 15.51 | 1.75 / 25.14 | element 3 |
| 6 | 214.66 | 2.85 | air |  |
| 7 | -283.61 | 7.43 | 1.7725 / 49.77 | element 4 |
| 8 | -67.86 | 0.3 | air |  |
| 9 | -1780.44 | 7.42 | 1.6968 / 56.47 | element 5 |
| 10 | -110.34 | 127.68 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 127.68 | mm | 0.511 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004493536_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file is 0.28 times as large as the lens in the patent.
