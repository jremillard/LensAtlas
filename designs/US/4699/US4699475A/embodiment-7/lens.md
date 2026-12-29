# Camera lens, 16 elements, 36.2 mm, f/3.5

- lens: US4699475A/embodiment-7
- source: US4699475A
- example: Embodiment 7 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.2
- f_number: 3.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Zoom lens including a wide angle of view". It
has 16 elements with spherical surfaces only. The focal length is 36.2 mm at f/3.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 11.72 behind surface 14, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.69 | 1.3 | 1.805 / 25.3 | element 1 |
| 2 | 58.13 | 0.4 | air |  |
| 3 | 66.23 | 6.2 | 1.603 / 60.6 | element 2 |
| 4 | -128.09 | 0.1 | air |  |
| 5 | 33.14 | 3.9 | 1.603 / 60.6 | element 3 |
| 6 | 67.54 | 1 | air |  |
| 7 | 62.79 | 1 | 1.796 / 45.5 | element 4 |
| 8 | 17.07 | 3 | air |  |
| 9 | -213.87 | 3.5 | 1.805 / 25.3 | element 5 |
| 10 | -20.49 | 1 | 1.796 / 45.5 | element 6 |
| 11 | -194.15 | 2.7 | air |  |
| 12 | -21.48 | 1 | 1.713 / 53.9 | element 7 |
| 13 | 17.23 | 3.5 | 1.796 / 40.9 | element 8 |
| 14 | -696.58 | 12.52 | air |  |
| 15 | 122.05 | 4 | 1.713 / 53.9 | element 9 |
| 16 | -24.8 | 0.4 | air |  |
| 17 | -21.54 | 1 | 1.805 / 25.3 | element 10 |
| 18 | -38.91 | 0.1 | air |  |
| 19 | 35.07 | 2 | 1.568 / 56 | element 11 |
| 20 | 72.08 | 10.84 | air |  |
| 21 | 21.96 | 4 | 1.563 / 60.8 | element 12 |
| 22 | 34.58 | 1.5 | 1.796 / 45.5 | element 13 |
| 23 | 20.5 | 2 | air |  |
| 24 | 104.25 | 4 | 1.518 / 60.3 | element 14 |
| 25 | -31.38 | 0.1 | air |  |
| 26 | -95.95 | 5.5 | 1.563 / 60.8 | element 15 |
| 27 | -16.37 | 1.4 | 1.796 / 40.9 | element 16 |
| 28 | -45.88 | 52.36 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.2 | mm | 0.145 | printed | the lens table of Embodiment 7 |
| bf | paraxial focus from the last surface of the table |  | 52.36 | mm | 0.209 | printed | the lens table of Embodiment 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004699475_Example07_Tale71.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 52.6018). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- The patent has the stop 0.8 in front of surface 15 at every position.
- Field: the plots of the patent are labelled up to this height.
