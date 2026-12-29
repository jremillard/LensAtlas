# Camera lens, 11 elements, 295.4 mm, f/2.91

- lens: US5627685A/example-1
- source: US5627685A
- example: Example 1 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 295.4
- f_number: 2.91
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Telephoto lens system". It has 11
elements with spherical surfaces only. The focal length is 295.4 mm at f/2.91.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 3.1279 behind surface 19, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.63.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 314.096 | 5.6467 | 1.51633 / 64.15 | element 1 |
| 2 | 1048.7373 | 0.15 | air |  |
| 3 | 118.867 | 14.0951 | 1.43875 / 94.97 | element 2 |
| 4 | -6593.8754 | 0.15 | air |  |
| 5 | 77.5748 | 12.9173 | 1.497 / 81.61 | element 3 |
| 6 | 235.7509 | 1.9026 | air |  |
| 7 | 241.6482 | 4.45 | 1.834 / 37.16 | element 4 |
| 8 | 73.2837 | 42.2 | air |  |
| 9 | 97.8095 | 10.7405 | 1.834 / 37.16 | element 5 |
| 10 | -2064.267 | 4.2924 | air |  |
| 11 | -215.9559 | 6.9192 | 1.80518 / 25.43 | element 6 |
| 12 | -88.4628 | 5.5 | 1.6727 / 32.1 | element 7 |
| 13 | 125.6399 | 5.1473 | air |  |
| 14 | 254.9981 | 3.3036 | 1.6134 / 43.84 | element 8 |
| 15 | 41.7484 | 8.7235 | 1.80518 / 25.43 | element 9 |
| 16 | 58.2961 | 40.8978 | air |  |
| 17 | 535.6268 | 2.24 | 1.58144 / 40.75 | element 10 |
| 18 | 79.1612 | 6.0962 | 1.48749 / 70.2 | element 11 |
| 19 | -115.5703 | 113.1481 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 295.4 | mm | 1.18 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05627685-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent ends the table with a plane stop 3.1279 behind surface 19.
- Field: the plots of the patent are labelled up to this height.
