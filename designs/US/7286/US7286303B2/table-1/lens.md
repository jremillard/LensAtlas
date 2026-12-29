# Camera lens, 9 elements, 45.3 mm, f/2.8

- lens: US7286303B2/table-1
- source: US7286303B2
- example: Table 1 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 45.3
- f_number: 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Tamron Co., Ltd. from the patent "Macro lens". It has 9 elements with spherical
surfaces only. The focal length is 45.3 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.633.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.9956 | 1.5 | 1.6968 / 55.5 | element 1 |
| 2 | 17.3927 | 2 | air |  |
| 3 | 35.0333 | 3 | 1.7552 / 27.5 | element 2 |
| 4 | 70.9037 | 1 | air |  |
| 5 | 20.4157 | 3.5 | 1.72 / 50.3 | element 3 |
| 6 | -304.9499 | 1 | air |  |
| 7 | 200 | 1.5 | 1.62004 / 36.3 | element 4 |
| 8 | 16.6496 | 4 | air |  |
| 9 | infinity | 4 | air | stop |
| 10 | -14.6537 | 2 | 1.71736 / 29.5 | element 5 |
| 11 | 233.334 | 5 | 1.7725 / 49.6 | element 6 |
| 12 | -20.0075 | 0.2 | air |  |
| 13 | 257.9798 | 3.5 | 1.72 / 50.3 | element 7 |
| 14 | -34.8265 | 0.669 | air |  |
| 15 | 61.6658 | 1 | 1.72 / 50.3 | element 8 |
| 16 | 36.9213 | 1.8 | air |  |
| 17 | 147.6397 | 3 | 1.54072 / 47.2 | element 9 |
| 18 | -182.6472 | 42.6054 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45.3 | mm | 0.181 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07286303-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- An AI read the variable spaces from the text of the patent.
- Field: the text prints this height.
