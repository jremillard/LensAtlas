# Camera lens, 8 elements, 100 mm, f/2.83

- lens: US4764000A/embodiment-8
- source: US4764000A
- example: Embodiment 8 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.83
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Telephoto lens system with three
relatively shiftable lens groups". It has 8 elements with spherical surfaces only. The focal length
is 100 mm at f/2.83.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 3.85 behind surface 10, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -526.906 | 3.2 | 1.51823 / 58.96 | element 1 |
| 2 | -112.249 | 0.15 | air |  |
| 3 | 38.629 | 5 | 1.691 / 54.75 | element 2 |
| 4 | 144.829 | 0.15 | air |  |
| 5 | 26.209 | 5.5 | 1.691 / 54.75 | element 3 |
| 6 | 74.864 | 0.33 | air |  |
| 7 | 93.593 | 2.5 | 1.74 / 31.72 | element 4 |
| 8 | 19.714 | 5 | air |  |
| 9 | 212.931 | 2.5 | 1.6968 / 56.47 | element 5 |
| 10 | 51.495 | 8.7 | air |  |
| 11 | -25.443 | 3.38 | 1.834 / 37.05 | element 6 |
| 12 | -26.167 | 24 | air |  |
| 13 | -27.741 | 2.8 | 1.80741 / 31.59 | element 7 |
| 14 | -33.723 | 0.15 | air |  |
| 15 | 133.487 | 4 | 1.58913 / 61.11 | element 8 |
| 16 | -80.018 | 43.153 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Embodiment 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004764000_Example08P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to this height.
