# Zoom lens for a 35 mm camera, 11 elements, 35.9 to 102.8 mm, f/3.5 to 4.5

- lens: US4634236A/embodiment-4
- source: US4634236A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.9 to 102.8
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
- Stop: 2.18 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d3 | d9 | d17 | d21 |
|---|---|---|---|---|---|---|
| 1 | 35.9 | 3.5 | 0.87 | 35.9 | 3.49 | 40.466 |
| 2 | 50 | not given | 13.24 | 22.66 | 7.87 | 42.4525 |
| 3 | 102.8 | 4.5 | 41.8 | 0.78 | 25.55 | 40.3527 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.272 | 1.5 | 1.80518 / 25.2 | element 1 |
| 2 | 63.291 | 5.56 | 1.816 / 46.6 | element 2 |
| 3 | infinity | d3 | air |  |
| 4 | 187.195 | 1.2 | 1.863 / 41.5 | element 3 |
| 5 | 20.714 | 6.4 | air |  |
| 6 | -70.881 | 1.4 | 1.618 / 63.4 | element 4 |
| 7 | 173.471 | 0.1 | air |  |
| 8 | 36.076 | 3.8 | 1.7552 / 27.5 | element 5 |
| 9 | 4990.77 | d9 | air |  |
| 10 | 32.512 | 3.74 | 1.757 / 47.7 | element 6 |
| 11 | 635.16 | 4.36 | air |  |
| 12 | 21.826 | 3.74 | 1.6968 / 55.5 | element 7 |
| 13 | 58.608 | 1.87 | air |  |
| 14 | -110.51 | 3.74 | 1.8466 / 23.9 | element 8 |
| 15 | 20.069 | 2.49 | air |  |
| 16 | 121.643 | 3.12 | 1.62588 / 35.7 | element 9 |
| 17 | -29.877 | d17 | air |  |
| 18 | 47.529 | 2.5 | 1.6206 / 38.3 | element 10 |
| 19 | 488.77 | 1 | air |  |
| 20 | -376.05 | 1.5 | 1.61762 / 52.7 | element 11 |
| 21 | 52.751 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9 | mm | 0.1615 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.225 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 102.8 | mm | 0.4626 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Space d9 holds a second stop of constant aperture, 19.44, 14.2, 2.5 mm behind surface 9 at the
  three positions. The table splits the space there (d9a and d9b). Here it is one space.
- Space d17 holds a second stop of constant aperture, -0.75, 0.63, 3.31 mm behind surface 17 at the
  three positions. The table splits the space there (d17a and d17b). Here it is one space.
- The table only says that the diaphragm stands between surfaces 11 and 12.
- The patent does not print the distance of the image. The last thickness is calculated: 40.466,
  42.452, 40.353 mm at the 3 positions.
- The F-number of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
