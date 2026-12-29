# Zoom lens, 14 elements, 102.5 to 390.1 mm, f/4.6 to 6.62

- lens: US5633759A/embodiment-2
- source: US5633759A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102.5 to 390.1
- f_number: 4.6 to 6.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Co., Ltd. from the patent "Zoom lens system". It has 14 elements with
spherical surfaces only. The focal length is 102.5 to 390.1 mm at f/4.6 to 6.62. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 9, at the distance s9 in the table, from the Zemax file. The patent
  prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | s9 | d20 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 102.5 | 4.6 | not given | 3.863 | 56.87 | 54.57 | 25.573 | 37.7499 |
| 2 | 200 | 6.3 | not given | 42.578 | 28.353 | 26.053 | 15.355 | 65.1204 |
| 3 | 390.1 | 6.62 | not given | 80.664 | 4.6 | 2.3 | 0.999 | 102.7467 |

The spaces d change between the positions. Their numbers are those of the surface before them. s9 is
the part of d9 in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 157.213 | 3.3 | 1.7495 / 35.04 | element 1 |
| 2 | 88.7 | 9.09 | 1.4931 / 83.58 | element 2 |
| 3 | -302.925 | 0.2 | air |  |
| 4 | 87.864 | 4.989 | 1.4931 / 83.58 | element 3 |
| 5 | 235.117 | d5 | air |  |
| 6 | -104.353 | 1.8 | 1.713 / 53.93 | element 4 |
| 7 | 71.982 | 5.202 | air |  |
| 8 | 104.848 | 3.092 | 1.7552 / 27.51 | element 5 |
| 9 | -486.232 | d9 | air |  |
| 10 | -93.851 | 1.7 | 1.713 / 53.93 | element 6 |
| 11 | 60.019 | 1.982 | air |  |
| 12 | 63.072 | 2.988 | 1.61293 / 36.96 | element 7 |
| 13 | 113.513 | 2.683 | air |  |
| 14 | 250.35 | 3.188 | 1.48749 / 70.44 | element 8 |
| 15 | -58.125 | 0.2 | air |  |
| 16 | 69.535 | 1.7 | 1.84666 / 23.82 | element 9 |
| 17 | 36.86 | 4.791 | 1.5168 / 64.2 | element 10 |
| 18 | -96.135 | 0.2 | air |  |
| 19 | 44.043 | 3.692 | 1.48749 / 70.44 | element 11 |
| 20 | -150.605 | d20 | air |  |
| 21 | 142.369 | 1.7 | 1.7545 / 51.57 | element 12 |
| 22 | 32.415 | 4.278 | air |  |
| 23 | -154.466 | 4.486 | 1.67339 / 29.25 | element 13 |
| 24 | -21.3 | 1.8 | 1.713 / 53.93 | element 14 |
| 25 | 283.83 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.5 | mm | 0.41 | printed | the lens table of Embodiment 2 |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | the lens table of Embodiment 2 |
| f_3 | focal length | position 3 | 390.1 | mm | 1.56 | printed | the lens table of Embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US005633759_Example02P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to this height.
