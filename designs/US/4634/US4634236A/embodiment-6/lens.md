# Zoom lens for a 35 mm camera, 10 elements, 35.88 to 102.78 mm, f/3.6 to 4.6

- lens: US4634236A/embodiment-6
- source: US4634236A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.88 to 102.78
- f_number: 3.6 to 4.6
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
- Stop: 2.1805 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d3 | d9 | d17 | d19 |
|---|---|---|---|---|---|---|
| 1 | 35.88 | 3.6 | 0.872 | 33.806 | 3.487 | 45.5196 |
| 2 | 49.83 | 4.1 | 12.183 | 21.626 | 13.104 | 45.4789 |
| 3 | 102.78 | 4.6 | 38.986 | 1.492 | 37.472 | 45.5515 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.272 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 66.445 | 5.558 | 1.81600 / 46.60 | element 2 |
| 3 | 84033.6 | d3 | air |  |
| 4 | 187.195 | 1.2 | 1.86300 / 41.50 | element 3 |
| 5 | 20.714 | 6.4 | air |  |
| 6 | -70.881 | 1.4 | 1.61800 / 63.40 | element 4 |
| 7 | 173.471 | 0.1 | air |  |
| 8 | 36.076 | 3.8 | 1.76182 / 26.55 | element 5 |
| 9 | 4990.87 | d9 | air |  |
| 10 | 33.59 | 3.738 | 1.75700 / 47.73 | element 6 |
| 11 | 327.361 | 4.361 | air |  |
| 12 | 24.128 | 3.738 | 1.69680 / 55.52 | element 7 |
| 13 | 64.83 | 1.869 | air |  |
| 14 | -147.772 | 3.738 | 1.84666 / 23.90 | element 8 |
| 15 | 21.629 | 2.492 | air |  |
| 16 | 104.115 | 3.115 | 1.62588 / 35.70 | element 9 |
| 17 | -36.988 | d17 | air |  |
| 18 | 63.882 | 3.115 | 1.62588 / 35.70 | element 10 |
| 19 | 114.951 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.88 | mm | 0.1615 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 49.83 | mm | 0.2242 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 102.78 | mm | 0.4625 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints 10.802 and 26.736 for d17b at the middle and long positions. With 7.802 and
  29.736 the focal lengths become 49.84 and 102.74 mm (printed 49.83 and 102.78; as printed they
  would be 50.36 and 101.69) and the image stays in one place at all three positions. These numbers
  are used: d17 = 5.302 + 7.802 and 7.736 + 29.736.
- Space d17 holds a second stop of constant aperture, 0.75, 5.302, 7.736 mm behind surface 17 at the
  three positions. The table splits the space there (d17a and d17b). Here it is one space.
- The table only says that the diaphragm stands between surfaces 11 and 12.
- The patent does not print the distance of the image. The last thickness is calculated: 45.520,
  45.479, 45.552 mm at the 3 positions. It stays the same, which supports the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
