# Camera lens, 9 elements, 121.168 mm, f/4

- lens: US4437734A/example-1
- source: US4437734A
- example: Example 1 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 121.168
- f_number: 4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Lenses capable of close-up photography". It has
9 elements with spherical surfaces only. The focal length is 121.168 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 34.608 behind surface 8, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 161.53 | 1.5 | 1.80518 / 25.5 | element 1 |
| 2 | 43.284 | 10 | 1.713 / 53.9 | element 2 |
| 3 | -181.654 | 0.2 | air |  |
| 4 | 73.861 | 5.5 | 1.713 / 53.9 | element 3 |
| 5 | -1704.595 | 0.925 | air |  |
| 6 | -108.243 | 4.7 | 1.7847 / 26.1 | element 4 |
| 7 | -34.631 | 2.3 | 1.6968 / 55.6 | element 5 |
| 8 | 49.671 | 36.408 | air |  |
| 9 | 26.35 | 13.6 | 1.713 / 53.9 | element 6 |
| 10 | 250 | 2.9 | 1.72342 / 38 | element 7 |
| 11 | 27.045 | 25.7 | air |  |
| 12 | -15.884 | 2.4 | 1.7847 / 26.1 | element 8 |
| 13 | -21.077 | 0.1 | air |  |
| 14 | 70.7 | 4.7 | 1.6228 / 56.7 | element 9 |
| 15 | -123.414 | 58.798 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 121.168 | mm | 0.485 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 58.798 | mm | 0.235 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004437734_Example01_Tale69.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d5 = 0.925, 16.141, 31.167; d8 = 36.408, 21.192, 6.166.
- The patent has the diaphragm 1.8 in front of surface 9.
- Field: the plots of the patent are labelled up to this height.
