# Camera lens, 17 elements, 36.16 mm, f/3.5

- lens: US4770511A/embodiment-2
- source: US4770511A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.16
- f_number: 3.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Zoom lens capable of accomplishing
macro-photography". It has 17 elements with spherical surfaces only. The focal length is 36.16 mm at
f/3.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 19.167 behind surface 13, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 158.96 | 1.5 | 1.80518 / 25.36 | element 1 |
| 2 | 64.18 | 8 | 1.49782 / 82.28 | element 2 |
| 3 | -138.79 | 0.1 | air |  |
| 4 | 47.22 | 4.3 | 1.67003 / 47.05 | element 3 |
| 5 | 127.19 | 1.266 | air |  |
| 6 | 133.06 | 1.3 | 1.90265 / 35.76 | element 4 |
| 7 | 23.64 | 2.9 | air |  |
| 8 | 154.62 | 4.2 | 1.80518 / 25.36 | element 5 |
| 9 | -32.48 | 1.1 | 1.80411 / 46.43 | element 6 |
| 10 | 117.17 | 2.7 | air |  |
| 11 | -25.41 | 1 | 1.713 / 53.97 | element 7 |
| 12 | 30.77 | 2.8 | 1.86074 / 23 | element 8 |
| 13 | 483.93 | 20.067 | air |  |
| 14 | -486.79 | 2.5 | 1.5168 / 64.12 | element 9 |
| 15 | -39.43 | 0.1 | air |  |
| 16 | 36.24 | 4.5 | 1.5186 / 70.08 | element 10 |
| 17 | -84.69 | 0.8 | air |  |
| 18 | -47.65 | 1 | 1.86074 / 23 | element 11 |
| 19 | -121.84 | 17.344 | air |  |
| 20 | 72.48 | 3 | 1.5168 / 64.12 | element 12 |
| 21 | -115.65 | 0.1 | air |  |
| 22 | 46.78 | 3.9 | 1.62041 / 60.29 | element 13 |
| 23 | 107.74 | 7 | air |  |
| 24 | -89.69 | 2 | 1.79631 / 40.98 | element 14 |
| 25 | 37.59 | 2.5 | air |  |
| 26 | -289.15 | 2.5 | 1.5168 / 64.12 | element 15 |
| 27 | -47.37 | 0.1 | air |  |
| 28 | 93.53 | 6.5 | 1.51835 / 60.34 | element 16 |
| 29 | -24.61 | 1.3 | 1.78797 / 47.53 | element 17 |
| 30 | -43.43 | 54.3714 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.16 | mm | 0.145 | printed | the lens table of Embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004770511_Example02_Tale47.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d5 = 1.266, 35.76, 11.26; d13 = 20.067, 1.686, 12.036; d19 = 17.344, 1.231, 7.881.
- Field: the plots of the patent are labelled up to this height.
