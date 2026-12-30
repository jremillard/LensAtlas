# Zoom lens, 8 elements, 111.6 to 117 mm, f/2.6

- lens: US6532342B2/embodiment-4
- source: US6532342B2
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 111.6 to 117
- f_number: 2.6
- half_field_deg: 10.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Pentax Corporation from the patent "Photographing lens system". It has 8 elements
with spherical surfaces only. The focal length is 111.6 to 117 mm at f/2.6. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 10. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image.

| position | focal length | object distance | F-number | d6 | d9 | d14 |
|---|---|---|---|---|---|---|
| 1 | 117 | infinity | 2.6 | 6.06 | 16.84 | 78.72268 |
| 2 | 116.41 | 5894.25 | not given | 7.03 | 15.87 | 78.72268 |
| 3 | 111.6 | 859.17 | not given | 13.26 | 9.64 | 78.72269 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.294 | 6.8 | 1.43875 / 95 | element 1 |
| 2 | -126.294 | 2.11 | air |  |
| 3 | 43.641 | 9.3 | 1.618 / 63.4 | element 2 |
| 4 | -259.602 | 0.52 | air |  |
| 5 | -171.674 | 2.76 | 1.64831 / 33.8 | element 3 |
| 6 | 87.189 | d6 | air |  |
| 7 | -99.555 | 4.2 | 1.84666 / 23.8 | element 4 |
| 8 | -49.411 | 2 | 1.51742 / 52.4 | element 5 |
| 9 | 36.085 | d9 | air |  |
| 10 | -59.794 | 1.5 | 1.69895 / 30.1 | element 6 |
| 11 | 103.384 | 5.63 | 1.804 / 46.6 | element 7 |
| 12 | -73.112 | 0.2 | air |  |
| 13 | -482.842 | 4.14 | 1.804 / 46.6 | element 8 |
| 14 | -75.925 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 117 | mm | 0.468 | printed | Embodiment 4 in text.md |
| magnification_2 | magnification | position 2 | -0.02 |  | 0.0004 | printed | Embodiment 4 in text.md |
| magnification_3 | magnification | position 3 | -0.146 |  | 0.000876 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a back focus of 80.47. It does not follow from the table: the focal length and
  the magnifications are right, but the image lies at 78.72. In all four examples the printed number
  is 1.4 to 2 mm larger. With the traced distance the shortest distance from the object to the film
  is 1000 mm in all four, as the patent says. So the traced distance is used.
- The lens focuses by moving its second group (surfaces 7 to 9). The object distances of positions 2
  and 3 are calculated from the printed spaces. The magnifications printed for them follow, and
  position 3 is about 1 m from the film, as the patent says.
- The diaphragm stands in front of surface 10. Its distance is not printed.
- The field is the one the patent gives for its lenses in general, a full angle of about 21 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
