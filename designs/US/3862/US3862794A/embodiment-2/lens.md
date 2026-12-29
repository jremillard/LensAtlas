# Camera lens, 9 elements, 100 mm, f/2

- lens: US3862794A/embodiment-2
- source: US3862794A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "LARGE-APERTURE RATIO RETROFOCUS LENS
SYSTEM". It has 9 elements with spherical surfaces only. The focal length is 100 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 3.571 behind surface 9, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 152.802 | 15.74 | 1.64 / 60.3 | element 1 |
| 2 | 651.702 | 0.53 | air |  |
| 3 | 184.493 | 5 | 1.50378 / 66.8 | element 2 |
| 4 | 43.128 | 13.3 | air |  |
| 5 | 80.507 | 7.31 | 1.50378 / 66.8 | element 3 |
| 6 | 55.504 | 27.73 | air |  |
| 7 | 329.365 | 3.72 | 1.50378 / 66.8 | element 4 |
| 8 | 67.631 | 31.6 | 1.72 / 46 | element 5 |
| 9 | infinity | 13.76 | air |  |
| 10 | 3194.398 | 21.77 | 1.788 / 47.5 | element 6 |
| 11 | -82.032 | 4.58 | air |  |
| 12 | -75.997 | 3.79 | 1.76182 / 26.6 | element 7 |
| 13 | 223.486 | 6.63 | air |  |
| 14 | -233.989 | 10.43 | 1.6968 / 55.6 | element 8 |
| 15 | -74.255 | 0.53 | air |  |
| 16 | 447.901 | 10.64 | 1.6968 / 55.6 | element 9 |
| 17 | -187.702 | 134.5733 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US003862794_Example02P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 1: 15.74 here, 15.7498 there;
  thickness of surface 2: 0.53 here, 0.535709 there; thickness of surface 4: 13.3 here, 13.2856
  there; thickness of surface 5: 7.31 here, 7.32135 there; thickness of surface 6: 27.73 here,
  27.714 there; thickness of surface 7: 3.72 here, 3.71425 there; thickness of surface 8: 31.6 here,
  31.6068 there; thickness of surface 9: 13.76 here, 13.7499 there; thickness of surface 10: 21.77
  here, 21.7855 there; thickness of surface 11: 4.58 here, 4.57138 there; thickness of surface 13:
  6.63 here, 6.64279 there; thickness of surface 15: 0.53 here, 0.535709 there.
- The Zemax file is 0.28 times as large as the lens in the patent.
- Field: the plots of the patent are labelled up to this angle.
