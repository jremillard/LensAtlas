# Zoom lens with 12.6 times range, long back focus, 3, f/1.6

- lens: US4281906A/embodiment-3
- source: US4281906A
- example: the lens table of embodiment 3 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 9.34 to 118.151
- f_number: 1.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 20 elements with spherical
surfaces only. The focal length is 9.34 to 118.151 mm. The table gives 2 positions.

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

| position | focal length | d8 | d15 | d18 | d36 |
|---|---|---|---|---|---|
| 1 | 9.34 | 0.57343 | 44.42402 | 3 | 56.99039 |
| 2 | 118.151 | 44.1407 | 2.7126 | 1.1441 | 56.97367 |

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
| 19 | infinity | 1.44 | air | stop |
| 20 | 184.65 | 5.8 | 1.5927 / 35.3 | element 11 |
| 21 | -34.15 | 0.15 | air |  |
| 22 | 795.29 | 8.9 | 1.51112 / 60.5 | element 12 |
| 23 | -21.19 | 1.3 | 1.883 / 40.8 | element 13 |
| 24 | -77.44 | 14 | air | asphere |
| 25 | 107.76 | 6 | 1.50137 / 56.4 | element 14 |
| 26 | -111.53 | 0.15 | air |  |
| 27 | 117.66 | 6.4 | 1.50137 / 56.4 | element 15 |
| 28 | -91.15 | 0.15 | air |  |
| 29 | -248.16 | 1.7 | 1.883 / 40.8 | element 16, asphere |
| 30 | 47.81 | 9.5 | 1.50048 / 65.9 | element 17 |
| 31 | -55.27 | 0.15 | air |  |
| 32 | 295.02 | 1.6 | 1.834 / 37.2 | element 18 |
| 33 | 33.97 | 9.5 | 1.48749 / 70.1 | element 19 |
| 34 | -115.62 | 0.15 | air |  |
| 35 | 41.25 | 7.2 | 1.48749 / 70.1 | element 20 |
| 36 | -216.98 | d36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 24 | 0 | 9.715045E-08 | -2.194778E-10 |
| 29 | 0 | -3.025447E-08 | 1.899578E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.34 | mm | 0.0374 | printed | the lens table of embodiment 3 in text.md |
| f_2 | focal length | position 2 | 118.151 | mm | 0.473 | printed | the lens table of embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first variable space at 118 mm is printed as 41.1407. Used here: 44.1407, as in the first
  table. With it the three spaces have the same sum at both ends and the focal length fits (118.20,
  with the printed value 90.9).
- The patent prints no F-number for the single embodiment. It says that the largest aperture of
  these lenses "reaches 1.6", and that value is used here.
- The printed back focal length 79.078 of embodiment 1 is 22 mm longer than the table gives. That
  fits a color prism of about 65 mm of glass in front of the image, which is not in the tables. With
  such a block the rays come together at F/1.6; without it the edge rays focus 1 mm short.
- The formula of the aspheric surfaces is only an image in the text. A and B are taken as the terms
  of the powers 4 and 6. With them, and with the prism, the rays at F/1.6 come together as in the
  other two embodiments; without them, or with other powers, they do not.
- The table was read by an AI from the text of the patent and traced before it was taken.
