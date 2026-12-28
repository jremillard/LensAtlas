# Telephoto lens, 13 elements, 200 mm, f/4

- lens: US5402268A/embodiment-1
- source: US5402268A
- example: Embodiment 1 in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200
- f_number: 4
- half_field_deg: 6.17
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Telephoto lens system allowing short-distance
photographing operation". It has 13 elements with spherical surfaces only. The focal length is 200
mm at f/4, with a half field of 6.17 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 14. The lens table prints only the whole space. The Zemax file has the
  stop 45.12 behind surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.165 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 197.971 | 2.5 | 1.80384 / 33.9 | element 1 |
| 2 | 85.604 | 7 | 1.49782 / 82.6 | element 2 |
| 3 | -206.085 | 0.3 | air |  |
| 4 | 71.626 | 6 | 1.49782 / 82.6 | element 3 |
| 5 | 432.817 | 6.64 | air |  |
| 6 | 79.137 | 2.5 | 1.79631 / 40.9 | element 4 |
| 7 | 39.959 | 8.8 | 1.60311 / 60.7 | element 5 |
| 8 | 484.258 | 5.14 | air |  |
| 9 | 196.475 | 2 | 1.6228 / 57 | element 6 |
| 10 | 31.414 | 5 | 1.80384 / 33.9 | element 7 |
| 11 | 62.33 | 3.7 | air |  |
| 12 | -105.523 | 4 | 1.80518 / 25.4 | element 8 |
| 13 | -59.02 | 2 | 1.62041 / 60.1 | element 9 |
| 14 | 49.151 | 45.12 | air |  |
| 15 | 1213.454 | 2 | 1.68893 / 31.1 | element 10 |
| 16 | 69.615 | 6 | 1.62041 / 60.1 | element 11 |
| 17 | -59.143 | 46.5 | air |  |
| 18 | -72.715 | 2.5 | 1.77279 / 49.4 | element 12 |
| 19 | -436.246 | 0.4 | air |  |
| 20 | 86.92 | 6 | 1.54814 / 45.9 | element 13 |
| 21 | 815.561 | 58.9638 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 58.9638 | mm | 0.236 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05402268-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
