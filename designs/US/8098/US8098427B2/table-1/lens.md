# Dry microscope objective, 100x, NA 0.85

- lens: US8098427B2/table-1
- source: US8098427B2
- example: Table 1, in text.md
- type: microscope objective
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- numerical_aperture: 0.85
- wavelength_um: 0.5876
- reading: AI

## Description

A dry microscope objective by Nikon Corporation with an unusually strong magnification for its
aperture and a long working distance, from the patent "Microscopic insemination viewing method". It
serves to choose a living sperm cell before it is put into an egg.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture.
- Field: not given in the text.
- Image plane: the specimen at the rear face of the cover glass, at the printed distance, the last
  thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.4804 | 1.9 | 1.92286 / 18.896 | patent surface 26 |
| 2 | -11.0118 | 1 | 1.8044 / 39.567 | patent surface 25 |
| 3 | 4.44814 | 1.4 | air | patent surface 24 |
| 4 | -5.87805 | 8.4 | 1.65412 / 39.682 | patent surface 23 |
| 5 | 7.03528 | 3.35 | 1.5924 / 68.328 | patent surface 22 |
| 6 | -27.89895 | 7.75003 | air | patent surface 21 |
| 7 | 59.9845 | 1.2 | 1.755 / 52.318 | patent surface 20 |
| 8 | 12.5334 | 6.3 | 1.49782 / 82.557 | patent surface 19 |
| 9 | -11.99437 | 1 | 1.72916 / 54.66 | patent surface 18 |
| 10 | -21.78198 | 1.52002 | air | patent surface 17 |
| 11 | 65.8669 | 3 | 1.49782 / 82.557 | patent surface 16 |
| 12 | -48.93548 | 0.2 | air | patent surface 15 |
| 13 | 23.0153 | 4.2 | 1.43385 / 95.247 | patent surface 14 |
| 14 | -28.67355 | 1 | 1.6134 / 44.266 | patent surface 13 |
| 15 | infinity | 0.2 | air | patent surface 12 |
| 16 | 14.5394 | 4.95 | 1.43385 / 95.247 | patent surface 11 |
| 17 | -24.11495 | 1 | 1.6134 / 44.266 | patent surface 10 |
| 18 | 174.834 | 0.2 | air | patent surface 9 |
| 19 | 14.7782 | 4.95 | 1.43385 / 95.247 | patent surface 8 |
| 20 | -24.27074 | 1 | 1.6134 / 44.266 | patent surface 7 |
| 21 | 46.5266 | 0.15 | air | patent surface 6 |
| 22 | 10.6607 | 2.83 | 1.49782 / 82.557 | patent surface 5 |
| 23 | 83.0402 | 0.1 | air | patent surface 4 |
| 24 | 4.72849 | 2.37 | 1.816 / 46.621 | patent surface 3 |
| 25 | 6.47161 | 2.50462 | air | patent surface 2 |
| 26 | infinity | 0.17 | 1.52216 / 58.8 | cover glass, patent surface 1 |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length, 200 mm divided by the magnification 100 |  | 2 | mm | 0.008 | printed | text and head of Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a magnification of 100 and names 200 mm as the focal length of the imaging lens,
  so the focal length is 2 mm.
- The head of the table prints a working distance of 1.4. The table itself has 2.50462 between the
  cover glass and the first lens; with it the light on the axis meets within 0.05 waves at NA 0.85,
  so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
