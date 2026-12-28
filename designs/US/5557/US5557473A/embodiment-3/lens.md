# Camera lens, 6 elements, 28.6 mm, f/2.86

- lens: US5557473A/embodiment-3
- source: US5557473A
- example: Embodiment 3 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.6
- f_number: 2.86
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Wide angle lens". It has 6 elements with
spherical surfaces only. The focal length is 28.6 mm at f/2.86, with a half field of 37.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.071 | 3 | 1.64831 / 33.8 | element 1 |
| 2 | -4003.097 | 0.2 | air |  |
| 3 | 62.375 | 2 | 1.6516 / 58.5 | element 2 |
| 4 | 15.301 | 21.1 | air |  |
| 5 | infinity | 1.1 | air |  |
| 6 | 26.626 | 6.3 | 1.79668 / 45.4 | element 3 |
| 7 | -60.568 | 1.4 | air |  |
| 8 | infinity | 3.6 | air | stop |
| 9 | -26.792 | 5.6 | 1.7847 / 26.1 | element 4 |
| 10 | 33.729 | 1.15 | air |  |
| 11 | -77.113 | 2.2 | 1.6968 / 55.6 | element 5 |
| 12 | -22.209 | 0.1 | air |  |
| 13 | 84.648 | 3 | 1.713 / 54 | element 6 |
| 14 | -47.047 | 38.09 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.6 | mm | 0.114 | printed | the lens table of Embodiment 3 |
| bf | paraxial focus from the last surface of the table |  | 38.09 | mm | 0.152 | printed | the lens table of Embodiment 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US005557473_Example03P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
