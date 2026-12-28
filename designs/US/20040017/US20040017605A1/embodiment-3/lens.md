# Telephoto lens, 12 elements, 248.858 mm, f/2.8

- lens: US20040017605A1/embodiment-3
- source: US20040017605A1
- example: Embodiment 3 in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 248.858
- f_number: 2.8
- half_field_deg: 2.33
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS OPTICAL CO., LTD. from the patent "Telephoto lens and telephoto lens
apparatus having the same". It has 12 elements with spherical surfaces only. The focal length is
248.858 mm at f/2.8, with a half field of 2.33 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.33 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 248.8583 | 6.2258 | 1.7495 / 35.28 | element 1 |
| 2 | 149.7739 | 2.182 | air |  |
| 3 | 133.6304 | 18.5 | 1.497 / 81.54 | element 2 |
| 4 | -317.0995 | 0.5859 | air |  |
| 5 | 130.9539 | 14.496 | 1.497 / 81.54 | element 3 |
| 6 | 938.4581 | 7.4719 | air |  |
| 7 | -399.8887 | 6 | 1.834 / 37.16 | element 4 |
| 8 | -5911.8564 | 69.4098 | air |  |
| 9 | -1176.4309 | 9.5252 | 1.84666 / 23.78 | element 5 |
| 10 | -139.4432 | 3.588 | 1.6393 / 44.87 | element 6 |
| 11 | -8552.4362 | 1.2541 | air |  |
| 12 | -1073.3817 | 3.4426 | 1.6968 / 55.53 | element 7 |
| 13 | 93.0994 | 3.1843 | air |  |
| 14 | 86.4715 | 3.5687 | 1.801 / 34.97 | element 8 |
| 15 | 57.056 | 1.6186 | air |  |
| 16 | 58.0496 | 12.1657 | 1.497 / 81.54 | element 9 |
| 17 | -190.395 | 21.721 | air |  |
| 18 | infinity | 12 | air | stop |
| 19 | -719.5271 | 4.568 | 1.56732 / 42.82 | element 10 |
| 20 | 52.1479 | 10.0933 | 1.8061 / 40.92 | element 11 |
| 21 | 529.2439 | 0.5526 | air |  |
| 22 | 68.1373 | 6.3521 | 1.6968 / 55.53 | element 12 |
| 23 | 42.0858 | 48.1069 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 248.8583 | mm | 0.995 | printed | the lens table of Embodiment 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20040017605_Example03P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
