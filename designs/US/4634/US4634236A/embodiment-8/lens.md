# Zoom lens for a 35 mm camera, 11 elements, 35.9 to 102.8 mm, f/3.5 to 4.5

- lens: US4634236A/embodiment-8
- source: US4634236A
- example: Embodiment 8, in text.md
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
- Stop: 2.1805 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d3 | d9 | d17 | d21 |
|---|---|---|---|---|---|---|
| 1 | 35.9 | 3.5 | 0.75 | 31.686 | 3.487 | 43.0771 |
| 2 | 50 | not given | 7.369 | 21.145 | 14.029 | 43.0754 |
| 3 | 102.8 | 4.5 | 25.915 | 2.042 | 33.131 | 43.0729 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.425 | 1.5 | 1.80518 / 25.4 | element 1 |
| 2 | 40.65 | 5.558 | 1.81600 / 46.6 | element 2 |
| 3 | 404.275 | d3 | air |  |
| 4 | 150.71 | 1.2 | 1.86300 / 41.5 | element 3 |
| 5 | 18.306 | 6.4 | air |  |
| 6 | -58.185 | 1.4 | 1.61800 / 63.4 | element 4 |
| 7 | 140.647 | 0.1 | air |  |
| 8 | 33.26 | 3.8 | 1.76182 / 26.7 | element 5 |
| 9 | 661.231 | d9 | air |  |
| 10 | 32.902 | 3.738 | 1.75700 / 47.7 | element 6 |
| 11 | 385.181 | 4.361 | air |  |
| 12 | 23.859 | 3.738 | 1.69680 / 55.5 | element 7 |
| 13 | 66.112 | 1.869 | air |  |
| 14 | -144.03 | 3.738 | 1.84666 / 23.9 | element 8 |
| 15 | 21.022 | 2.492 | air |  |
| 16 | 106.023 | 3.115 | 1.62004 / 36.3 | element 9 |
| 17 | -36.988 | d17 | air |  |
| 18 | 46.559 | 3 | 1.66892 / 45.0 | element 10 |
| 19 | 231.635 | 1 | air |  |
| 20 | 179.356 | 1 | 1.62135 / 61.3 | element 11 |
| 21 | 63.1 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9 | mm | 0.1615 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.225 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 102.8 | mm | 0.4626 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Space d9 holds a second stop of constant aperture, 12.542, 1.542, 1.042 mm behind surface 9 at the
  three positions. The table splits the space there (d9a and d9b). Here it is one space.
- Space d17 holds a second stop of constant aperture, -0.25, 4.292, 6.394 mm behind surface 17 at
  the three positions. The table splits the space there (d17a and d17b). Here it is one space.
- The table only says that the diaphragm stands between surfaces 11 and 12.
- The patent does not print the distance of the image. The last thickness is calculated: 43.077,
  43.075, 43.073 mm at the 3 positions. It stays the same, which supports the table.
- The F-number of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
