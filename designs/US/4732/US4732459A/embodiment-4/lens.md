# Camera lens, 11 elements, 300 mm, f/2

- lens: US4732459A/embodiment-4
- source: US4732459A
- example: Embodiment 4 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Fast telephoto lens". It has 11 elements with
spherical surfaces only. The focal length is 300 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 27.388 behind surface 13, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 443.373 | 14.5 | 1.49782 / 82.3 | element 1 |
| 2 | -745.663 | 0.5 | air |  |
| 3 | 235.41 | 21 | 1.49782 / 82.3 | element 2 |
| 4 | -599.816 | 6.85 | air |  |
| 5 | -527.848 | 6 | 1.7495 / 35.2 | element 3 |
| 6 | 473.787 | 1.7 | air |  |
| 7 | 176.9 | 15 | 1.49782 / 82.3 | element 4 |
| 8 | 558.189 | 102.701 | air |  |
| 9 | 749.672 | 8 | 1.79504 / 28.6 | element 5 |
| 10 | -189.496 | 3.65 | 1.51454 / 54.6 | element 6 |
| 11 | 125.271 | 12 | air |  |
| 12 | -148.765 | 4.8 | 1.4645 / 65.8 | element 7 |
| 13 | 97.985 | 28.388 | air |  |
| 14 | -1754.216 | 1.5 | 1.68893 / 31.1 | element 8 |
| 15 | 110 | 7.75 | 1.6935 / 53.8 | element 9 |
| 16 | -317.94 | 2 | air |  |
| 17 | 169.454 | 2.4 | 1.69895 / 30.1 | element 10 |
| 18 | 113.525 | 8 | 1.6968 / 55.6 | element 11 |
| 19 | -254.06 | 112.223 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | the lens table of Embodiment 4 |
| bf | paraxial focus from the last surface of the table |  | 112.223 | mm | 0.449 | printed | the lens table of Embodiment 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004732459_Example04P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to this height.
