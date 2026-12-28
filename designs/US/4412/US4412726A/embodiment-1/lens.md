# Fisheye lens, 9 elements, 1 mm, f/2.8

- lens: US4412726A/embodiment-1
- source: US4412726A
- example: Embodiment 1 in text.md
- type: fisheye lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A fisheye lens by Minolta Camera Kabushiki Kaisha from the patent "Fish eye lens system". It has 9
elements with spherical surfaces only. The focal length is 1 mm at f/2.8, with a half field of 90
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 11. The lens table prints only the whole space. The Zemax file has the
  stop 0.1 behind surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.7745 | 0.1299 | 1.713 / 53.93 | element 1 |
| 2 | 0.8821 | 0.5688 | air |  |
| 3 | 1.6822 | 0.0938 | 1.618 / 63.38 | element 2 |
| 4 | 0.8064 | 0.3313 | air |  |
| 5 | 1.6265 | 0.4838 | 1.59551 / 39.23 | element 3 |
| 6 | -0.7284 | 0.0969 | 1.6228 / 56.98 | element 4 |
| 7 | 8.3331 | 0.05 | air |  |
| 8 | 7.6334 | 0.1875 | 1.805 / 40.97 | element 5 |
| 9 | infinity | 0.0806 | air |  |
| 10 | infinity | 0.0938 | 1.581 / 41 |  |
| 11 | infinity | 0.2413 | air |  |
| 12 | -2.8724 | 0.05 | 1.5927 / 35.29 | element 6 |
| 13 | 2.8034 | 0.25 | 1.6405 / 60.08 | element 7 |
| 14 | -1.1513 | 0.0063 | air |  |
| 15 | 3.2583 | 0.2919 | 1.48749 / 70.15 | element 8 |
| 16 | -0.8827 | 0.0913 | 1.80518 / 25.43 | element 9 |
| 17 | -1.7116 | 2.294 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 2.294 | mm | 0.00918 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04412726-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com
  by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the
  printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 2.30733). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
