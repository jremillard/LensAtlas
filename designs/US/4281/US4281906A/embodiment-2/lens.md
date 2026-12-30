# Zoom lens with 12.6 times range, long back focus, 2, f/1.6

- lens: US4281906A/embodiment-2
- source: US4281906A
- example: the lens table of embodiment 2 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 9.347 to 118.182
- f_number: 1.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 17 elements with spherical
surfaces only. The focal length is 9.347 to 118.182 mm. The table gives 2 positions.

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

| position | focal length | d8 | d15 | d18 | d31 |
|---|---|---|---|---|---|
| 1 | 9.347 | 0.75 | 45.3729 | 1.7472 | 56.99454 |
| 2 | 118.182 | 44.1841 | 2.5235 | 1.1625 | 56.98458 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 705.47 | 2.5 | 1.80518 / 25.4 | element 1 |
| 2 | 90.71 | 5.8 | air |  |
| 3 | 528.96 | 6.2 | 1.497 / 81.6 | element 2 |
| 4 | -189.48 | 0.17 | air |  |
| 5 | 103.4 | 12.24 | 1.43387 / 95.1 | element 3 |
| 6 | -136.99 | 0.17 | air |  |
| 7 | 52.57 | 10.34 | 1.6968 / 55.5 | element 4 |
| 8 | 219.36 | d8 | air |  |
| 9 | 71.98 | 1 | 1.883 / 40.8 | element 5 |
| 10 | 17.87 | 3.75 | air |  |
| 11 | -110.47 | 0.8 | 1.804 / 46.6 | element 6 |
| 12 | 78.62 | 3.8 | air |  |
| 13 | -15.56 | 1 | 1.7725 / 49.6 | element 7 |
| 14 | 121.38 | 3.52 | 1.92286 / 21.3 | element 8 |
| 15 | -31.11 | d15 | air |  |
| 16 | -24.59 | 0.9 | 1.7725 / 49.6 | element 9 |
| 17 | 36.26 | 4.3 | 1.80518 / 25.4 | element 10 |
| 18 | -269.5 | d18 | air |  |
| 19 | infinity | 2.84 | air | stop |
| 20 | -176.46 | 3.96 | 1.7552 / 27.5 | element 11 |
| 21 | -40.58 | 0.17 | air |  |
| 22 | 90.99 | 10.86 | 1.48749 / 70.1 | element 12 |
| 23 | -23.6 | 1.3 | 1.834 / 37.2 | element 13 |
| 24 | -54.3 | 21.69 | air |  |
| 25 | -1049.55 | 6.25 | 1.60311 / 60.7 | element 14 |
| 26 | -47.85 | 0.17 | air |  |
| 27 | 95.9 | 1.65 | 1.80518 / 25.4 | element 15 |
| 28 | 31.11 | 9.07 | 1.48749 / 70.1 | element 16 |
| 29 | -220.14 | 0.17 | air |  |
| 30 | 41.33 | 5.74 | 1.48749 / 70.1 | element 17 |
| 31 | 208.11 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.347 | mm | 0.0374 | printed | the lens table of embodiment 2 in text.md |
| f_2 | focal length | position 2 | 118.182 | mm | 0.473 | printed | the lens table of embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first variable space at 118 mm is printed as 38.6023. Used here: 44.1841. The three variable
  spaces have the sum 47.870 at the short end, and with this value they have it at the long end too;
  the focal length then fits (118.21, with the printed value 77.1).
- The patent prints no F-number for the single embodiment. It says that the largest aperture of
  these lenses "reaches 1.6", and that value is used here.
- The printed back focal length 79.078 of embodiment 1 is 22 mm longer than the table gives. That
  fits a color prism of about 65 mm of glass in front of the image, which is not in the tables. With
  such a block the rays come together at F/1.6; without it the edge rays focus 1 mm short.
- The table was read by an AI from the text of the patent and traced before it was taken.
