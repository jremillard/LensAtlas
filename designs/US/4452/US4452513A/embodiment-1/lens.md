# Camera lens, 13 elements, 80 mm, f/4

- lens: US4452513A/embodiment-1
- source: US4452513A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 80
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Zoom lens capable of close range photography
and method of focusing the same to a short distance". It has 13 elements with spherical surfaces
only. The focal length is 80 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 14. The lens table prints only the whole space. The Zemax file has the
  stop 15.21 behind surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.097 | 1.7 | 1.80518 / 25.4 | element 1 |
| 2 | 62.65 | 8.1 | 1.62041 / 60.3 | element 2 |
| 3 | -716 | 0.1 | air |  |
| 4 | 134.056 | 4 | 1.5168 / 64.1 | element 3 |
| 5 | 603.844 | 3.034 | air |  |
| 6 | -300 | 1 | 1.78797 / 47.5 | element 4 |
| 7 | 55 | 6.1 | 1.7552 / 27.6 | element 5 |
| 8 | -40 | 0.9 | 1.58144 / 40.8 | element 6 |
| 9 | 56.331 | 4.1 | air |  |
| 10 | -44.35 | 1.1 | 1.58913 / 61.2 | element 7 |
| 11 | 177.834 | 30.972 | air |  |
| 12 | 155 | 5.5 | 1.62041 / 60.3 | element 8 |
| 13 | -31.792 | 0.9 | 1.7552 / 27.6 | element 9 |
| 14 | -68.917 | 16.708 | air |  |
| 15 | 41.667 | 5.3 | 1.67025 / 57.6 | element 10 |
| 16 | 217.9 | 2 | air |  |
| 17 | -692.473 | 2 | 1.79504 / 28.6 | element 11 |
| 18 | 299.735 | 53.4 | air |  |
| 19 | -23.344 | 2.4 | 1.79668 / 45.5 | element 12 |
| 20 | -36.254 | 0.2 | air |  |
| 21 | 72 | 5.3 | 1.58267 / 46.5 | element 13 |
| 22 | -334.14 | 41.366 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 80 | mm | 0.32 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 41.366 | mm | 0.165 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004452513_Example01P.zmx` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
