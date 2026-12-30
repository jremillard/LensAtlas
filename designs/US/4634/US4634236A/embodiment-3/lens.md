# Zoom lens for a 35 mm camera, 10 elements, 35.9 to 102.8 mm, f/3.5 to 4.5

- lens: US4634236A/embodiment-3
- source: US4634236A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 10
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
negative, positive and positive power. 10 elements, all surfaces spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 2.185 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d3 | d9 | d17 | d19 |
|---|---|---|---|---|---|---|
| 1 | 35.9 | 3.5 | 0.75 | 32.26 | 3.49 | 44.9281 |
| 2 | 50 | not given | 8.41 | 21.28 | 15.47 | 43.9232 |
| 3 | 102.8 | 4.5 | 30.18 | 1.49 | 34.26 | 44.92 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.442 | 1.5 | 1.80518 / 25.2 | element 1 |
| 2 | 45.872 | 5.56 | 1.816 / 46.6 | element 2 |
| 3 | 433.366 | d3 | air |  |
| 4 | 163.377 | 1.2 | 1.863 / 41.5 | element 3 |
| 5 | 19.184 | 6.4 | air |  |
| 6 | -60.424 | 1.4 | 1.618 / 63.4 | element 4 |
| 7 | 167.764 | 0.1 | air |  |
| 8 | 34.436 | 3.8 | 1.76182 / 26.6 | element 5 |
| 9 | 1325.9 | d9 | air |  |
| 10 | 33.066 | 3.74 | 1.757 / 47.7 | element 6 |
| 11 | 327.361 | 4.37 | air |  |
| 12 | 24.128 | 3.74 | 1.6968 / 55.5 | element 7 |
| 13 | 64.83 | 1.87 | air |  |
| 14 | -147.772 | 3.74 | 1.84666 / 23.9 | element 8 |
| 15 | 21.269 | 2.49 | air |  |
| 16 | 104.115 | 3.12 | 1.62588 / 35.7 | element 9 |
| 17 | -36.988 | d17 | air |  |
| 18 | 42.771 | 3.12 | 1.62588 / 35.7 | element 10 |
| 19 | 66.606 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9 | mm | 0.1615 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.225 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 102.8 | mm | 0.4626 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Space d17 holds a second stop of constant aperture, -0.25, 6.73, 8.52 mm behind surface 17 at the
  three positions. The table splits the space there (d17a and d17b). Here it is one space.
- The table only says that the diaphragm stands between surfaces 11 and 12.
- The patent does not print the distance of the image. The last thickness is calculated: 44.928,
  43.923, 44.920 mm at the 3 positions.
- The F-number of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
