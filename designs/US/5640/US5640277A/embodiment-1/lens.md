# Camera lens, 9 elements, 85 mm, f/1.43

- lens: US5640277A/embodiment-1
- source: US5640277A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85
- f_number: 1.43
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Large aperture medium telephoto lens system". It
has 9 elements with spherical surfaces only. The focal length is 85 mm at f/1.43.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.6447 | 10.4 | 1.603 / 65.42 | element 1 |
| 2 | 386.2789 | 0.1 | air |  |
| 3 | 41.3841 | 8.1 | 1.80411 / 46.55 | element 2 |
| 4 | 69.6421 | 4.7 | air |  |
| 5 | 108.1534 | 2.4 | 1.71736 / 29.46 | element 3 |
| 6 | 28.1317 | 17.7999 | air |  |
| 7 | 46.3814 | 4.4 | 1.80454 / 39.61 | element 4 |
| 8 | 238.4203 | 2.4 | air |  |
| 9 | -84.9337 | 2.2 | 1.64831 / 33.75 | element 5 |
| 10 | 44.2102 | 4 | air |  |
| 11 | infinity | 3.4 | air | stop |
| 12 | -53.7011 | 2 | 1.6727 / 32.17 | element 6 |
| 13 | 65.2634 | 9.5 | 1.86994 / 39.82 | element 7 |
| 14 | -57.8447 | 0.1 | air |  |
| 15 | 93.4589 | 3.5 | 1.78797 / 47.47 | element 8 |
| 16 | -213.8583 | 1.2001 | air |  |
| 17 | -326.6053 | 2 | 1.7481 / 52.3 | element 9 |
| 18 | -245.1387 | 38.12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85.0001 | mm | 0.34 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 38.12 | mm | 0.152 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US005640277_Example01_Tale41.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d6 = 17.7999, 6.9908; d16 = 1.2001, 12.0092.
- Field: the plots of the patent are labelled up to this height.
