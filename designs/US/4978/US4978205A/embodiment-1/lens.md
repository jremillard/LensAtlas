# Telephoto lens, 11 elements, 297 mm, f/2.8

- lens: US4978205A/embodiment-1
- source: US4978205A
- example: Embodiment 1 in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 297
- f_number: 2.8
- half_field_deg: 4.15
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Vibration-isolating optical system". It has
11 elements with spherical surfaces only. The focal length is 297 mm at f/2.8, with a half field of
4.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 12. The lens table prints only the whole space. The Zemax file has the
  stop 4 behind surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.927 | 15.6 | 1.49782 / 82.6 | element 1 |
| 2 | 13476.664 | 0.3 | air |  |
| 3 | 114.12 | 16.5 | 1.49782 / 82.6 | element 2 |
| 4 | -473.43 | 3.7 | air |  |
| 5 | -370.5 | 4.5 | 1.7495 / 35.2 | element 3 |
| 6 | 307.534 | 35.98 | air |  |
| 7 | 83.463 | 2.3 | 1.713 / 53.9 | element 4 |
| 8 | 37.445 | 12.9 | 1.5186 / 69.9 | element 5 |
| 9 | 179.291 | 3.01 | air |  |
| 10 | 221.841 | 7.6 | 1.80384 / 33.9 | element 6 |
| 11 | -81.907 | 1.9 | 1.60311 / 60.7 | element 7 |
| 12 | 89.196 | 5.4 | air |  |
| 13 | -140 | 1.9 | 1.7481 / 52.3 | element 8 |
| 14 | 70.483 | 14.84 | air |  |
| 15 | 135.437 | 6.9 | 1.49782 / 82.6 | element 9 |
| 16 | -72.013 | 1.6 | air |  |
| 17 | -51.654 | 6.5 | 1.79504 / 28.6 | element 10 |
| 18 | -207.775 | 5.5 | air |  |
| 19 | -336.248 | 5.6 | 1.75692 / 31.6 | element 11 |
| 20 | -66.78 | 38.35 | air |  |
| 21 | infinity | 2 | 1.5168 / 64.1 |  |
| 22 | infinity | 78.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 297 | mm | 1.19 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 78.5 | mm | 0.314 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04978205-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
