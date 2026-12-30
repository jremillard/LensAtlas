# Zoom lens for a 35 mm camera, 11 elements, 35.88 to 102.78 mm, f/3.6 to 4.1

- lens: US4634236A/embodiment-7
- source: US4634236A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.88 to 102.78
- f_number: 3.6 to 4.1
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

| position | focal length | F-number | d3 | d9 | d17 | d20 |
|---|---|---|---|---|---|---|
| 1 | 35.88 | 3.6 | 0.75 | 32.712 | 4.55 | 43.0156 |
| 2 | 49.83 | not given | 7.942 | 20.519 | 15.267 | 43.0147 |
| 3 | 102.78 | 4.1 | 27.815 | 0.309 | 40.241 | 43.0133 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.818 | 1.5 | 1.76182 / 26.55 | element 1 |
| 2 | 43.478 | 5.558 | 1.77250 / 49.77 | element 2 |
| 3 | 584.982 | d3 | air |  |
| 4 | 137.535 | 1.2 | 1.80500 / 39.75 | element 3 |
| 5 | 18.718 | 6.7 | air |  |
| 6 | -58.401 | 1.4 | 1.61800 / 63.40 | element 4 |
| 7 | 169.678 | 0.1 | air |  |
| 8 | 34.205 | 3.8 | 1.76182 / 26.55 | element 5 |
| 9 | 515.722 | d9 | air |  |
| 10 | 33.965 | 3.738 | 1.75700 / 47.73 | element 6 |
| 11 | 301.263 | 4.361 | air |  |
| 12 | 23.931 | 3.738 | 1.64050 / 60.08 | element 7 |
| 13 | 64.373 | 1.869 | air |  |
| 14 | -130.822 | 3.738 | 1.80518 / 25.43 | element 8 |
| 15 | 21.818 | 2.492 | air |  |
| 16 | 105.599 | 3.115 | 1.64769 / 33.88 | element 9 |
| 17 | -36.988 | d17 | air |  |
| 18 | 43.716 | 3 | 1.62135 / 61.28 | element 10 |
| 19 | 328.623 | 2 | 1.62588 / 35.70 | element 11 |
| 20 | 64.863 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.88 | mm | 0.1615 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 49.83 | mm | 0.2242 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 102.78 | mm | 0.4625 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints 11.441 for d9b at the long position, the same number as for d17a. It cannot be
  right: the focal length would be 80.16 instead of 102.78 mm. The value here was calculated: with
  d9 = 0.309 in all (d9b = 0.677) the focal length is 102.78 mm and the image stays in the same
  place (43.01 mm) as at the other two positions.
- Space d9 holds a second stop of constant aperture, 9.404, 3.25, -0.368 mm behind surface 9 at the
  three positions. The table splits the space there (d9a and d9b). Here it is one space.
- Space d17 holds a second stop of constant aperture, 0.75, 5.967, 11.441 mm behind surface 17 at
  the three positions. The table splits the space there (d17a and d17b). Here it is one space.
- The table only says that the diaphragm stands between surfaces 11 and 12.
- The patent does not print the distance of the image. The last thickness is calculated: 43.016,
  43.015, 43.013 mm at the 3 positions. It stays the same, which supports the table.
- The F-number of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
