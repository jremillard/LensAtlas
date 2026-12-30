# Zoom lens with 12.6 times range, long back focus, 1, f/1.6

- lens: US4281906A/embodiment-1
- source: US4281906A
- example: the lens table of embodiment 1 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 9.345 to 118.123
- f_number: 1.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 19 elements with spherical
surfaces only. The focal length is 9.345 to 118.123 mm. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d8 | d15 | d18 | d34 |
|---|---|---|---|---|---|
| 1 | 9.345 | 0.60003 | 44.39432 | 3.0031 | 56.93547 |
| 2 | 118.123 | 44.1407 | 2.7126 | 1.1441 | 56.91873 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2337.7 | 2.5 | 1.80518 / 25.4 | element 1 |
| 2 | 107.51 | 3.84 | air |  |
| 3 | 330.35 | 8.4 | 1.43387 / 95.1 | element 2 |
| 4 | -123.7 | 0.15 | air |  |
| 5 | 181.98 | 8.36 | 1.497 / 81.6 | element 3 |
| 6 | -158.76 | 0.15 | air |  |
| 7 | 52.34 | 10.76 | 1.6968 / 55.5 | element 4 |
| 8 | 237.88 | d8 | air |  |
| 9 | 61.1 | 1 | 1.883 / 40.8 | element 5 |
| 10 | 18.77 | 3.8 | air |  |
| 11 | -63.98 | 0.8 | 1.804 / 46.6 | element 6 |
| 12 | 82.33 | 3.76 | air |  |
| 13 | -16.14 | 0.8 | 1.7725 / 49.6 | element 7 |
| 14 | 307.48 | 3.2 | 1.92286 / 21.3 | element 8 |
| 15 | -28.88 | d15 | air |  |
| 16 | -26.2 | 0.9 | 1.7725 / 49.6 | element 9 |
| 17 | 29.28 | 3.7 | 1.80518 / 25.4 | element 10 |
| 18 | -786.13 | d18 | air |  |
| 19 | infinity | 2.24 | air | stop |
| 20 | -160.22 | 3.88 | 1.58144 / 40.7 | element 11 |
| 21 | -35.7 | 0.15 | air |  |
| 22 | 82 | 10.11 | 1.56732 / 42.8 | element 12 |
| 23 | -21.9 | 1.2 | 1.883 / 40.8 | element 13 |
| 24 | -73.59 | 14.87 | air |  |
| 25 | 65.4 | 9.55 | 1.51112 / 60.5 | element 14 |
| 26 | -57.48 | 0.15 | air |  |
| 27 | -1739.44 | 1.2 | 1.883 / 40.8 | element 15 |
| 28 | 37.25 | 10.97 | 1.50048 / 65.9 | element 16 |
| 29 | -64.96 | 0.15 | air |  |
| 30 | 10851 | 1.2 | 1.834 / 37.2 | element 17 |
| 31 | 32.11 | 9.89 | 1.48749 / 70.1 | element 18 |
| 32 | -87.01 | 0.15 | air |  |
| 33 | 38.76 | 9.25 | 1.48749 / 70.1 | element 19 |
| 34 | -121 | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.345 | mm | 0.0374 | printed | the lens table of embodiment 1 in text.md |
| f_2 | focal length | position 2 | 118.123 | mm | 0.472 | printed | the lens table of embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no F-number for the single embodiment. It says that the largest aperture of
  these lenses "reaches 1.6", and that value is used here.
- The printed back focal length 79.078 of embodiment 1 is 22 mm longer than the table gives. That
  fits a color prism of about 65 mm of glass in front of the image, which is not in the tables. With
  such a block the rays come together at F/1.6; without it the edge rays focus 1 mm short.
- The table was read by an AI from the text of the patent and traced before it was taken.
