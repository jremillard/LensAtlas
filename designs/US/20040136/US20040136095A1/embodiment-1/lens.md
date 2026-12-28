# Camera lens, 11 elements, 35.76 mm, f/3.6

- lens: US20040136095A1/embodiment-1
- source: US20040136095A1
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.76
- f_number: 3.6
- half_field_deg: 44.35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens from the patent "Retrofocus, wide-angle lens". It has 11 elements with spherical
surfaces only. The focal length is 35.76 mm at f/3.6, with a half field of 44.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 12. The lens table prints only the whole space. The Zemax file has the
  stop 3.25 behind surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.773 | 8.08 | 1.7433 / 49.2 | element 1 |
| 2 | 145.341 | 0.15 | air |  |
| 3 | 50.635 | 2.44 | 1.84666 / 23.8 | element 2 |
| 4 | 21.362 | 6.71 | air |  |
| 5 | 50.584 | 2.04 | 1.834 / 37.3 | element 3 |
| 6 | 22.224 | 7.08 | air |  |
| 7 | -71.429 | 20.95 | 1.48749 / 70.4 | element 4 |
| 8 | -50.034 | 0.2 | air |  |
| 9 | 66.905 | 1.33 | 1.713 / 53.9 | element 5 |
| 10 | 28.05 | 0.18 | air |  |
| 11 | 31.476 | 17.17 | 1.80518 / 25.4 | element 6 |
| 12 | 199.466 | 8.15 | air |  |
| 13 | -61.313 | 7.41 | 1.51742 / 52.2 | element 7 |
| 14 | -29.147 | 7.82 | air |  |
| 15 | 67.765 | 10.22 | 1.834 / 37.3 | element 8 |
| 16 | 29.528 | 16.64 | 1.497 / 81.5 | element 9 |
| 17 | -21.25 | 0.07 | air |  |
| 18 | -21.658 | 2.13 | 1.84666 / 23.9 | element 10 |
| 19 | -39.582 | 0.2 | air |  |
| 20 | -55.071 | 4.18 | 1.48749 / 70.4 | element 11 |
| 21 | -41.535 | 61 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.76 | mm | 0.143 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 61 | mm | 0.244 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20040136095_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
