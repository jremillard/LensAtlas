# Zoom lens for a 35 mm camera, 11 elements, 28.8 to 82.5 mm, f/3.5 to 4.5

- lens: US4634236A/embodiment-2
- source: US4634236A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 82.5
- f_number: 3.5 to 4.5
- wavelength_um: 0.5876
- reading: AI

## Description

A compact zoom lens by Minolta for a 35 mm single-lens reflex camera, in four groups of positive,
negative, positive and positive power. 11 elements, all surfaces spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 1.165 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d3 | d9 | d17 | d21 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.5 | 0.97 | 26.96 | 2.82 | 40.1955 |
| 2 | 50 | not given | 16.1 | 11.83 | 16.81 | 41.3594 |
| 3 | 82.5 | 4.5 | 26.83 | 1.1 | 36.76 | 42.1827 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.428 | 1.5 | 1.80518 / 25.2 | element 1 |
| 2 | 59.556 | 6.3 | 1.81600 / 46.6 | element 2 |
| 3 | 501.94 | d3 | air |  |
| 4 | 76.595 | 1.2 | 1.82050 / 43.0 | element 3 |
| 5 | 16.532 | 7.38 | air |  |
| 6 | -187.25 | 1 | 1.63854 / 55.6 | element 4 |
| 7 | 41.542 | 1.18 | air |  |
| 8 | 27.474 | 3.3 | 1.80518 / 25.2 | element 5 |
| 9 | 104.628 | d9 | air |  |
| 10 | 29.811 | 2.99 | 1.75450 / 51.6 | element 6 |
| 11 | 813.69 | 2.33 | air |  |
| 12 | 18.961 | 2.8 | 1.69680 / 55.5 | element 7 |
| 13 | 31.875 | 1.45 | air |  |
| 14 | -102.772 | 2.91 | 1.84666 / 23.9 | element 8 |
| 15 | 20.01 | 2.2 | air |  |
| 16 | 79.388 | 3.3 | 1.61293 / 37.0 | element 9 |
| 17 | -25.768 | d17 | air |  |
| 18 | 84.829 | 2.5 | 1.66755 / 42.0 | element 10 |
| 19 | -5051.357 | 0.79 | air |  |
| 20 | 356.278 | 1.5 | 1.62588 / 35.7 | element 11 |
| 21 | 166.333 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.1296 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.225 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.3712 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Space d17 holds a second stop of constant aperture, 0.84, 1.49, 12.31 mm behind surface 17 at the
  three positions. The table splits the space there (d17a and d17b). Here it is one space.
- The table only says that the diaphragm stands between surfaces 11 and 12.
- The patent does not print the distance of the image. The last thickness is calculated: 40.195,
  41.359, 42.183 mm at the 3 positions.
- The F-number of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
