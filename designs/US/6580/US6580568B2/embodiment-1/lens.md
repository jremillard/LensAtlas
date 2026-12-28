# Telephoto lens, 7 elements, 292.35 mm, f/5.7

- lens: US6580568B2/embodiment-1
- source: US6580568B2
- example: Embodiment 1 in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 292.35
- f_number: 5.7
- half_field_deg: 6.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Pentax Corporation from the patent "Telephoto lens system". It has 7 elements
with spherical surfaces only. The focal length is 292.35 mm at f/5.7, with a half field of 6.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.7 | 7.85 | 1.48749 / 70.2 | element 1 |
| 2 | -249.207 | 0.3 | air |  |
| 3 | 65.656 | 8.22 | 1.497 / 81.6 | element 2 |
| 4 | -4951.776 | 0.99 | air |  |
| 5 | -355.189 | 3.1 | 1.66998 / 39.3 | element 3 |
| 6 | 85.68 | 30.51 | air |  |
| 7 | 535.1 | 2.6 | 1.65412 / 39.7 | element 4 |
| 8 | 50.46 | 9.63 | air |  |
| 9 | 58 | 3.81 | 1.80518 / 25.4 | element 5 |
| 10 | 95 | 20.25 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 2639.805 | 4.44 | 1.56732 / 42.8 | element 6 |
| 13 | -75.123 | 33.84 | air |  |
| 14 | -54.636 | 2.3 | 1.834 / 37.2 | element 7 |
| 15 | -118.5 | 116.6632 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 292.35 | mm | 1.17 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06580568-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
