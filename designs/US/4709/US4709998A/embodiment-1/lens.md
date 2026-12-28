# Telephoto lens, 9 elements, 100 mm, f/3.6

- lens: US4709998A/embodiment-1
- source: US4709998A
- example: Embodiment 1 in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.6
- half_field_deg: 7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Optical Co., Ltd. from the patent "Telephoto lens system". It has 9
elements with spherical surfaces only. The focal length is 100 mm at f/3.6, with a half field of 7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 7.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.011 | 3.92 | 1.48749 / 70.15 | element 1 |
| 2 | 728.935 | 0.17 | air |  |
| 3 | 44.498 | 3.98 | 1.456 / 90.31 | element 2 |
| 4 | -192.731 | 0.91 | air |  |
| 5 | -177.214 | 1.65 | 1.6727 / 32.1 | element 3 |
| 6 | 84.509 | 0.17 | air |  |
| 7 | 26.5 | 2.67 | 1.48749 / 70.15 | element 4 |
| 8 | 54.802 | 10.17 | air |  |
| 9 | 185.681 | 1.99 | 1.80518 / 25.43 | element 5 |
| 10 | -105.924 | 0.97 | 1.6125 / 44.9 | element 6 |
| 11 | 16.356 | 18.26 | air | stop |
| 12 | 32.629 | 1.59 | 1.51728 / 69.56 | element 7 |
| 13 | 86.198 | 2.16 | air |  |
| 14 | -162.379 | 1.65 | 1.66446 / 35.71 | element 8 |
| 15 | -36.411 | 0.91 | air |  |
| 16 | -33.495 | 0.97 | 1.6779 / 50.72 | element 9 |
| 17 | -206.402 | 33.5098 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04709998-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d13 = 2.16, 10.71.
