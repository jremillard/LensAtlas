# Zoom lens, 13 elements, 80 to 195.2 mm, f/4

- lens: US4452513A/embodiment-1
- source: US4452513A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 80 to 195.2
- f_number: 4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Zoom lens capable of close range photography and
method of focusing the same to a short distance". It has 13 elements with spherical surfaces only.
The focal length is 80 to 195.2 mm at f/4. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 14, at the distance s14 in the table, from the Zemax file. The patent
  prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | s14 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 80 | 4 | not given | 3.034 | 30.972 | 16.708 | 15.208 | 41.3657 |
| 2 | 195.2 | 4 | not given | 43.15 | 1.366 | 6.198 | 4.698 | 41.3667 |

The spaces d change between the positions. Their numbers are those of the surface before them. s14 is
the part of d14 in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.097 | 1.7 | 1.80518 / 25.4 | element 1 |
| 2 | 62.65 | 8.1 | 1.62041 / 60.3 | element 2 |
| 3 | -716 | 0.1 | air |  |
| 4 | 134.056 | 4 | 1.5168 / 64.1 | element 3 |
| 5 | 603.844 | d5 | air |  |
| 6 | -300 | 1 | 1.78797 / 47.5 | element 4 |
| 7 | 55 | 6.1 | 1.7552 / 27.6 | element 5 |
| 8 | -40 | 0.9 | 1.58144 / 40.8 | element 6 |
| 9 | 56.331 | 4.1 | air |  |
| 10 | -44.35 | 1.1 | 1.58913 / 61.2 | element 7 |
| 11 | 177.834 | d11 | air |  |
| 12 | 155 | 5.5 | 1.62041 / 60.3 | element 8 |
| 13 | -31.792 | 0.9 | 1.7552 / 27.6 | element 9 |
| 14 | -68.917 | d14 | air |  |
| 15 | 41.667 | 5.3 | 1.67025 / 57.6 | element 10 |
| 16 | 217.9 | 2 | air |  |
| 17 | -692.473 | 2 | 1.79504 / 28.6 | element 11 |
| 18 | 299.735 | 53.4 | air |  |
| 19 | -23.344 | 2.4 | 1.79668 / 45.5 | element 12 |
| 20 | -36.254 | 0.2 | air |  |
| 21 | 72 | 5.3 | 1.58267 / 46.5 | element 13 |
| 22 | -334.14 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80 | mm | 0.32 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 195.2 | mm | 0.781 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004452513_Example01P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to this height.
