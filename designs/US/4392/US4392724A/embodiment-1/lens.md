# Telephoto lens, 10 elements, 105 mm, f/2.8

- lens: US4392724A/embodiment-1
- source: US4392724A
- example: Embodiment 1 in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 105
- f_number: 2.8
- half_field_deg: 11.62
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nippon Kogaku K.K. from the patent "Lens system capable of short distance
photography". It has 10 elements with spherical surfaces only. The focal length is 105 mm at f/2.8,
with a half field of 11.62 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 9. The lens table prints only the whole space. The Zemax file has the
  stop 1.5 behind surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.625 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.5 | 5 | 1.77279 / 49.4 | element 1 |
| 2 | -1042.7 | 0.15 | air |  |
| 3 | 29 | 5 | 1.717 / 48.1 | element 2 |
| 4 | 57 | 2 | air |  |
| 5 | 91.28 | 2 | 1.7495 / 35.2 | element 3 |
| 6 | 24.131 | 13.9866 | air |  |
| 7 | -31.19 | 2 | 1.68893 / 31.1 | element 4 |
| 8 | 300 | 10.5 | 1.7335 / 51.1 | element 5 |
| 9 | -41.983 | 3 | air |  |
| 10 | 310.3 | 5 | 1.6935 / 53.8 | element 6 |
| 11 | -70.248 | 8.1258 | air |  |
| 12 | -191.637 | 4 | 1.59507 / 35.5 | element 7 |
| 13 | -55.637 | 2 | air |  |
| 14 | -114.216 | 1.8 | 1.79668 / 45.5 | element 8 |
| 15 | 50.88 | 1.8 | air |  |
| 16 | 45.69 | 6 | 1.59507 / 35.5 | element 9 |
| 17 | -175.85 | 4.6 | air |  |
| 18 | -38.545 | 2 | 1.80454 / 39.6 | element 10 |
| 19 | -77.213 | 43.1068 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 105 | mm | 0.42 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004392724_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
