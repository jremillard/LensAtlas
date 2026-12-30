# Zoom lens, 8 elements, 17.8 to 9.2 mm, f/1.69 to 1.44

- lens: US4984876A/embodiment-18
- source: US4984876A
- example: Embodiment 18, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.8 to 9.2
- f_number: 1.69 to 1.44
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
with spherical surfaces only. The focal length is 17.8 to 9.2 mm at f/1.69 to 1.44. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 17.8 | 1.69 | not given | 9.639 | 2.7 | 1.5 | 2 | 1.921157 |
| 2 | not given | not given | not given | 4.56 | 7.779 | 1.581 | 1.919 | 1.920743 |
| 3 | 9.2 | 1.44 | not given | 1 | 11.339 | 1.905 | 1.595 | 1.920683 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.523 | 1.3 | 1.84666 / 23.8 |  |
| 2 | 16.313 | 1.4 | air |  |
| 3 | 22.834 | 4 | 1.713 / 53.9 |  |
| 4 | -73.034 | d4 | air |  |
| 5 | -74.054 | 1 | 1.713 / 53.9 |  |
| 6 | 8.398 | 1.9 | air |  |
| 7 | 8.527 | 2.2 | 1.84666 / 23.8 |  |
| 8 | 9.738 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 10.039 | 3.8 | 1.78831 / 47.3 |  |
| 11 | -27.952 | 1.7 | air |  |
| 12 | -11.342 | 3.1 | 1.84666 / 23.8 |  |
| 13 | 11.656 | 0.9 | air |  |
| 14 | 103.09 | 2.8 | 1.78831 / 47.3 |  |
| 15 | -13.056 | 0.1 | air |  |
| 16 | 12.383 | 3.7 | 1.7725 / 49.8 |  |
| 17 | -1026.032 | d17 | air |  |
| 18 | infinity | 8.6 | 1.5168 / 64.1 | plate |
| 19 | infinity | d19 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.8 | mm | 0.0712 | printed | heading of Table 18 in text.md |
| f_3 | focal length | position 3 | 9.2 | mm | 0.0368 | printed | heading of Table 18 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal length of the two ends only.
- Stop: the text says that the diaphragm is in front of the third lens unit. It is the plane surface
  in air.
- Space 4 at the tele end is 9.639 in the lens table and 8.639 in the list of spaces. With 9.639 the
  sum of spaces 4 and 8 is the same at all positions, and the focal length is exact.
- The table was read by an AI from the text of the patent and traced before it was taken.
