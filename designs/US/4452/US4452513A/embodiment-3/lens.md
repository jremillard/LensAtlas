# Zoom lens, 15 elements, 200 to 400 mm, f/4

- lens: US4452513A/embodiment-3
- source: US4452513A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 200 to 400
- f_number: 4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Zoom lens capable of close range photography and
method of focusing the same to a short distance". It has 15 elements with spherical surfaces only.
The focal length is 200 to 400 mm at f/4. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | s14 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 200 | 4 | not given | 50.635 | 56.297 | 15.464 | 13.964 | 69.8286 |
| 2 | 400 | 4 | not given | 111.267 | 3.155 | 7.975 | 6.475 | 69.8279 |

The spaces d change between the positions. Their numbers are those of the surface before them. s14 is
the part of d14 in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 239.867 | 3.3 | 1.75692 / 31.7 | element 1 |
| 2 | 140.839 | 14 | 1.49782 / 82.3 | element 2 |
| 3 | -430 | 0.2 | air |  |
| 4 | 155 | 7 | 1.49782 / 82.3 | element 3 |
| 5 | 240.871 | d5 | air |  |
| 6 | -366.2 | 2.5 | 1.78797 / 47.5 | element 4 |
| 7 | 143.2 | 8 | 1.7552 / 27.6 | element 5 |
| 8 | -110.916 | 2.2 | 1.5168 / 64.1 | element 6 |
| 9 | 100.127 | 7.5 | air |  |
| 10 | -117.97 | 2.5 | 1.80218 / 44.7 | element 7 |
| 11 | -5626.023 | d11 | air |  |
| 12 | 184.117 | 10 | 1.49782 / 82.3 | element 8 |
| 13 | -68.32 | 1.9 | 1.75692 / 31.7 | element 9 |
| 14 | -123.6 | d14 | air |  |
| 15 | 70.18 | 11 | 1.49782 / 82.3 | element 10 |
| 16 | -130.821 | 10 | air |  |
| 17 | -96.159 | 3 | 1.78797 / 47.5 | element 11 |
| 18 | -900.35 | 0.6 | air |  |
| 19 | 37 | 6.5 | 1.5168 / 64.1 | element 12 |
| 20 | 41.623 | 66 | air |  |
| 21 | -26.71 | 2.5 | 1.77279 / 49.4 | element 13 |
| 22 | -81.538 | 0.1 | air |  |
| 23 | 168 | 2 | 1.7335 / 51.1 | element 14 |
| 24 | 72 | 6.5 | 1.58144 / 40.8 | element 15 |
| 25 | -55.442 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 200 | mm | 0.8 | printed | the lens table of Embodiment 3 |
| f_2 | focal length | position 2 | 400 | mm | 1.6 | printed | the lens table of Embodiment 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004452513_Example03P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to this height.
