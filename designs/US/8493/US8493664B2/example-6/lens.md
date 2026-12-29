# Camera lens, 14 elements, 59.99 mm, f/2.88

- lens: US8493664B2/example-6
- source: US8493664B2
- example: Example 6 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 59.99
- f_number: 2.88
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Close-up lens, imaging apparatus, and method for
focusing close-up lens". It has 14 elements with spherical surfaces only. The focal length is 59.99
mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 12.82448 behind surface 13, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.63.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.6392 | 2 | 1.883 / 40.77 | element 1 |
| 2 | 24.1735 | 4.5 | air |  |
| 3 | 107.0994 | 3.2 | 1.83481 / 42.72 | element 2 |
| 4 | -118.9379 | 0.1 | air |  |
| 5 | 23.9586 | 2.2 | 1.48749 / 70.24 | element 3 |
| 6 | 22.1799 | 1.7 | air |  |
| 7 | 43.401 | 3.5 | 1.56384 / 60.69 | element 4 |
| 8 | -804.1163 | 3.53723 | air |  |
| 9 | -81.7637 | 1.6 | 1.883 / 40.77 | element 5 |
| 10 | 49.2732 | 3.4322 | air |  |
| 11 | -35.4331 | 2.1 | 1.72 / 43.69 | element 6 |
| 12 | 32.3118 | 8 | 1.883 / 40.77 | element 7 |
| 13 | -30.39 | 34.47093 | air |  |
| 14 | 69.6837 | 4.5 | 1.497 / 81.61 | element 8 |
| 15 | -45.6572 | 0.1 | air |  |
| 16 | 63.7316 | 5.3 | 1.48749 / 70.24 | element 9 |
| 17 | -33.6688 | 1.6 | 1.84666 / 23.78 | element 10 |
| 18 | -91.3448 | 3.17811 | air |  |
| 19 | 661.9601 | 4.5 | 1.84666 / 23.78 | element 11 |
| 20 | -27.3275 | 1.8 | 1.7552 / 27.51 | element 12 |
| 21 | 36.2356 | 2.6 | air |  |
| 22 | -215.2877 | 2.8 | 1.84666 / 23.78 | element 13 |
| 23 | -38.5091 | 0.9 | air |  |
| 24 | -28.6608 | 1.5 | 1.755 / 52.32 | element 14 |
| 25 | -121.5032 | 39.9 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 59.99 | mm | 0.24 | printed | the lens table of Example 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08493664-6.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- An AI read the variable spaces from the text of the patent.
- In the patent the stop is a surface of its own. It prints both parts of the space: 12.82448 to the
  stop and 21.64645 from there.
- Field: the plots of the patent are labelled up to this height.
