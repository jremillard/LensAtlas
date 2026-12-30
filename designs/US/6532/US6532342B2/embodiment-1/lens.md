# Zoom lens, 8 elements, 112.67 to 117 mm, f/2.6

- lens: US6532342B2/embodiment-1
- source: US6532342B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 112.67 to 117
- f_number: 2.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Pentax Corporation from the patent "Photographing lens system". It has 8 elements
with spherical surfaces only. The focal length is 112.67 to 117 mm at f/2.6. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 10. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image.

| position | focal length | object distance | F-number | d6 | d9 | d14 |
|---|---|---|---|---|---|---|
| 1 | 117 | infinity | 2.6 | 5.29 | 18.3 | 81.57743 |
| 2 | 116.59 | 5946.88 | not given | 6.31 | 17.28 | 81.57742 |
| 3 | 112.67 | 856.22 | not given | 12.99 | 10.6 | 81.57733 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.332 | 5.75 | 1.72916 / 54.7 | element 1 |
| 2 | -240.546 | 1.01 | air |  |
| 3 | 45.7 | 9.2 | 1.497 / 81.6 | element 2 |
| 4 | -177.826 | 0.23 | air |  |
| 5 | -159.988 | 2.76 | 1.64769 / 33.8 | element 3 |
| 6 | 108.068 | d6 | air |  |
| 7 | -144.27 | 4 | 1.84666 / 23.8 | element 4 |
| 8 | -62.674 | 4 | 1.54814 / 45.8 | element 5 |
| 9 | 38.175 | d9 | air |  |
| 10 | -39.721 | 1.5 | 1.6727 / 32.1 | element 6 |
| 11 | 303.045 | 5.91 | 1.804 / 46.6 | element 7 |
| 12 | -50.157 | 0.2 | air |  |
| 13 | -366.502 | 4.24 | 1.804 / 46.6 | element 8 |
| 14 | -72.903 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 117 | mm | 0.468 | printed | Embodiment 1 in text.md |
| magnification_2 | magnification | position 2 | -0.02 |  | 0.0004 | printed | Embodiment 1 in text.md |
| magnification_3 | magnification | position 3 | -0.148 |  | 0.000888 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a back focus of 83.53. It does not follow from the table: the focal length and
  the magnifications are right, but the image lies at 81.58. In all four examples the printed number
  is 1.4 to 2 mm larger. With the traced distance the shortest distance from the object to the film
  is 1000 mm in all four, as the patent says. So the traced distance is used.
- The lens focuses by moving its second group (surfaces 7 to 9). The object distances of positions 2
  and 3 are calculated from the printed spaces. The magnifications printed for them follow, and
  position 3 is about 1 m from the film, as the patent says.
- The table was read by an AI from the text of the patent and traced before it was taken.
