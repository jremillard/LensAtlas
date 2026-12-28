# Camera lens, 13 elements, 82.43 mm, f/4.5

- lens: US6052235A/embodiment-6
- source: US6052235A
- example: Embodiment 6 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 82.43
- f_number: 4.5
- half_field_deg: 14.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto zoom lens". It has
13 elements with spherical surfaces only. The focal length is 82.43 mm at f/4.5, with a half field
of 14.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.17 | 6.32 | 1.48749 / 70.2 | element 1 |
| 2 | -624.975 | 0.15 | air |  |
| 3 | 98.5 | 2.5 | 1.80518 / 25.4 | element 2 |
| 4 | 65 | 0.41 | air |  |
| 5 | 68.597 | 7.22 | 1.48749 / 70.2 | element 3 |
| 6 | 413.302 | 4.87 | air |  |
| 7 | -1590 | 1.6 | 1.757 / 47.8 | element 4 |
| 8 | 19.92 | 5.18 | 1.84666 / 23.9 | element 5 |
| 9 | 55.762 | 3.15 | air |  |
| 10 | -48.094 | 1.4 | 1.83481 / 42.7 | element 6 |
| 11 | 238.573 | 24.29 | air |  |
| 12 | infinity | 0.6 | air | stop |
| 13 | 161.88 | 3.41 | 1.72 / 43.7 | element 7 |
| 14 | -81.843 | 0.1 | air |  |
| 15 | 41.189 | 4.27 | 1.48749 / 70.2 | element 8 |
| 16 | -460.253 | 6.99 | air |  |
| 17 | 48.28 | 4.9 | 1.48749 / 70.2 | element 9 |
| 18 | -48.28 | 1.4 | 1.80518 / 25.4 | element 10 |
| 19 | 77 | 27 | air |  |
| 20 | 76.7 | 3.66 | 1.51633 / 64.1 | element 11 |
| 21 | -76.7 | 17.72 | air |  |
| 22 | -26.946 | 1.5 | 1.7725 / 49.6 | element 12 |
| 23 | 50.845 | 4.87 | 1.78472 / 25.7 | element 13 |
| 24 | -74.42 | 38.981 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 82.43 | mm | 0.33 | printed | the lens table of Embodiment 6 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US006052235_Example06P.zmx` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
