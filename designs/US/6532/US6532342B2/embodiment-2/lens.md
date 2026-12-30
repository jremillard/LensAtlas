# Zoom lens, 8 elements, 112.28 to 117 mm, f/2.6

- lens: US6532342B2/embodiment-2
- source: US6532342B2
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 112.28 to 117
- f_number: 2.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Pentax Corporation from the patent "Photographing lens system". It has 8 elements
with spherical surfaces only. The focal length is 112.28 to 117 mm at f/2.6. The table gives 3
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
| 1 | 117 | infinity | 2.6 | 6.41 | 16.78 | 80.27151 |
| 2 | 116.55 | 5944.46 | not given | 7.35 | 15.83 | 80.27151 |
| 3 | 112.28 | 859.69 | not given | 13.45 | 9.73 | 80.27144 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.411 | 6.2 | 1.56907 / 71.3 | element 1 |
| 2 | -171.269 | 0.49 | air |  |
| 3 | 43.807 | 9.4 | 1.56907 / 71.3 | element 2 |
| 4 | -226.101 | 0.39 | air |  |
| 5 | -171.986 | 2.76 | 1.62588 / 35.7 | element 3 |
| 6 | 83.847 | d6 | air |  |
| 7 | -121.22 | 4.2 | 1.84666 / 23.8 | element 4 |
| 8 | -51.459 | 2 | 1.58267 / 46.6 | element 5 |
| 9 | 37.967 | d9 | air |  |
| 10 | -54.512 | 1.5 | 1.6727 / 32.1 | element 6 |
| 11 | 86.868 | 6.44 | 1.804 / 46.6 | element 7 |
| 12 | -60.267 | 0.2 | air |  |
| 13 | -798.973 | 3.91 | 1.804 / 46.6 | element 8 |
| 14 | -96.484 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 117 | mm | 0.468 | printed | Embodiment 2 in text.md |
| magnification_2 | magnification | position 2 | -0.02 |  | 0.0004 | printed | Embodiment 2 in text.md |
| magnification_3 | magnification | position 3 | -0.147 |  | 0.000882 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a back focus of 81.65. It does not follow from the table: the focal length and
  the magnifications are right, but the image lies at 80.27. In all four examples the printed number
  is 1.4 to 2 mm larger. With the traced distance the shortest distance from the object to the film
  is 1000 mm in all four, as the patent says. So the traced distance is used.
- The lens focuses by moving its second group (surfaces 7 to 9). The object distances of positions 2
  and 3 are calculated from the printed spaces. The magnifications printed for them follow, and
  position 3 is about 1 m from the film, as the patent says.
- The table was read by an AI from the text of the patent and traced before it was taken.
