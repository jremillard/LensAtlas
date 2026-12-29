# Zoom lens, 14 elements, 66.923 to 194.149 mm

- lens: US4568150A/embodiment-4
- source: US4568150A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 66.923 to 194.149
- f_number: 4.24
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 14 elements with
spherical surfaces only. The focal length is 66.923 to 194.149 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d15 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 66.923 | 4.24 | 17.9 | 2.128 | 36.355 | 10.982 | 43.6564 |
| 2 | 113.941 | 4.24 | not given | 24.404 | 23.26 | 1.8 | 43.6575 |
| 3 | 194.149 | 4.24 | not given | 37.471 | 0.976 | 11.017 | 43.6581 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.0059 | 2.6 | 1.78472 / 25.68 | element 1 |
| 2 | 58.416 | 6.8 | 1.62299 / 58.14 | element 2 |
| 3 | infinity | 0.15 | air |  |
| 4 | 88.051 | 4.6 | 1.62299 / 58.14 | element 3 |
| 5 | infinity | d5 | air |  |
| 6 | -212.454 | 1.7 | 1.7432 / 49.31 | element 4 |
| 7 | 24.101 | 3.4 | 1.78472 / 25.68 | element 5 |
| 8 | 35.649 | 4 | air |  |
| 9 | -53.172 | 1.6 | 1.7725 / 49.66 | element 6 |
| 10 | 95.653 | 0.64 | air |  |
| 11 | 68.31 | 3.2 | 1.78472 / 25.68 | element 7 |
| 12 | -233.9318 | d12 | air |  |
| 13 | 117.339 | 5.8 | 1.51112 / 60.48 | element 8 |
| 14 | -30.722 | 2 | 1.78472 / 25.68 | element 9 |
| 15 | -52.837 | d15 | air |  |
| 16 | infinity | 1.7 | air | stop |
| 17 | 26.4827 | 5.6 | 1.50048 / 65.99 | element 10 |
| 18 | infinity | 2.2 | air |  |
| 19 | -128.0029 | 2 | 1.8061 / 40.95 | element 11 |
| 20 | 199.5243 | 19.9834 | air |  |
| 21 | 100.7291 | 3.6 | 1.51742 / 52.41 | element 12 |
| 22 | -63.4132 | 10.9209 | air |  |
| 23 | -19.6359 | 1.8 | 1.7725 / 49.66 | element 13 |
| 24 | -81.8964 | 8.5646 | air |  |
| 25 | 113.1923 | 4 | 1.51112 / 60.48 | element 14 |
| 26 | -132.6134 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 66.923 | mm | 0.268 | printed | the lens table of Embodiment 4 |
| f_2 | focal length | position 2 | 113.941 | mm | 0.456 | printed | the lens table of Embodiment 4 |
| f_3 | focal length | position 3 | 194.149 | mm | 0.777 | printed | the lens table of Embodiment 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004568150_Example04P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to these angles.
- Aperture: the plots of the patent are labelled with this F-number.
