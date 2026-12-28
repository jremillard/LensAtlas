# Telephoto lens, 7 elements, 135 mm, f/2

- lens: US4908639A/embodiment-2
- source: US4908639A
- example: Embodiment 2 in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 135
- f_number: 2
- half_field_deg: 9
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Optical system having a variable out-of-focus
state". It has 7 elements with spherical surfaces only. The focal length is 135 mm at f/2, with a
half field of 9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 7. The lens table prints only the whole space. The Zemax file has the
  stop 9.11 behind surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58 | 14.5 | 1.620409 / 60.14 | element 1 |
| 2 | -569.905 | 3 | 1.648311 / 33.75 | element 2 |
| 3 | 897.932 | 10 | air |  |
| 4 | 44.435 | 8 | 1.713 / 53.93 | element 3 |
| 5 | 100.005 | 2.6 | air |  |
| 6 | 626.47 | 3 | 1.749501 / 35.19 | element 4 |
| 7 | 32.305 | 37.2882 | air |  |
| 8 | -40.174 | 3 | 1.68893 / 31.08 | element 5 |
| 9 | -2506.608 | 7 | air |  |
| 10 | -412.962 | 5 | 1.76684 / 46.8 | element 6 |
| 11 | -58.526 | 0.2 | air |  |
| 12 | 165.943 | 4 | 1.796681 / 45.37 | element 7 |
| 13 | -136.822 | 61.145 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 135 | mm | 0.54 | printed | the lens table of Embodiment 2 |
| bf | paraxial focus from the last surface of the table |  | 61.145 | mm | 0.245 | printed | the lens table of Embodiment 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004908639_Example02_Tale32.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d3 = 10, 10, 10.2; d7 = 37.2882, 30.4792, 30.6648.
