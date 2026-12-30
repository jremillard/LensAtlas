# Zoom lens, 15 elements, 81.4 to 194.2 mm, f/4

- lens: US4439017A/embodiment-1
- source: US4439017A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 81.4 to 194.2
- f_number: 4
- half_field_deg: 15 to 6.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 15 elements with spherical
surfaces only. The focal length is 81.4 to 194.2 mm at f/4, with a half field of 15 to 6.25 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d12 | d15 | d27 | half field (deg) |
|---|---|---|---|---|---|---|
| 1 | 81.4 | 1.65 | 29.52 | 12 | 40.39547 | 15 |
| 2 | 122.4 | 22.38 | 19.62 | 1.17 | 40.39048 | not given |
| 3 | 194.2 | 37.65 | 2.23 | 3.29 | 40.40497 | 6.25 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.84 | 2.8 | 1.72825 / 28.5 | element 1 |
| 2 | 62.77 | 7.21 | 1.497 / 81.6 | element 2 |
| 3 | -758 | 0.16 | air |  |
| 4 | 96.72 | 5.3 | 1.49831 / 65 | element 3 |
| 5 | -877.93 | d5 | air |  |
| 6 | -2966.17 | 1.59 | 1.713 / 53.9 | element 4 |
| 7 | 74 | 2.12 | air |  |
| 8 | -398.95 | 4.56 | 1.80518 / 25.4 | element 5 |
| 9 | -36.16 | 1.59 | 1.6968 / 55.5 | element 6 |
| 10 | 200.51 | 2.55 | air |  |
| 11 | -54.81 | 1.59 | 1.6968 / 55.5 | element 7 |
| 12 | 348.75 | d12 | air |  |
| 13 | 168.68 | 6.36 | 1.618 / 63.4 | element 8 |
| 14 | -33.68 | 1.5 | 1.7552 / 27.5 | element 9 |
| 15 | -67.15 | d15 | air |  |
| 16 | 36.91 | 3.61 | 1.497 / 81.6 | element 10 |
| 17 | 109.76 | 2.95 | air |  |
| 18 | 46.8 | 4.93 | 1.56873 / 63.1 | element 11 |
| 19 | 120.01 | 3.22 | air |  |
| 20 | -519.351 | 1.5 | 1.834 / 37.2 | element 12 |
| 21 | 145.18 | 38.33 | air |  |
| 22 | 86.55 | 2.3 | 1.60342 / 38 | element 13 |
| 23 | -851.34 | 3.57 | air |  |
| 24 | -23.19 | 1.5 | 1.7725 / 49.6 | element 14 |
| 25 | -178.28 | 0.15 | air |  |
| 26 | 70.73 | 4.5 | 1.60562 / 43.7 | element 15 |
| 27 | -95.86 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 81.4 | mm | 0.326 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 122.4 | mm | 0.49 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 194.2 | mm | 0.777 | printed | Embodiment 1 in text.md |
| f_g1 | focal length, surfaces 16 to 27 |  | 117.4 | mm | 0.4696 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal length of surfaces 16 to 19 is 59.97, the calculated one 61.11. In the other
  examples it agrees to four digits, and their images are about four times sharper on the axis. So
  one more number of surfaces 16 to 19 must be wrong in the print. Several changes of one digit
  would fit, so the table stays as printed there.
- Field: the text gives 12.5 to 30 degrees for the lenses of this invention together.
- One misprint of the patent text is corrected here: the radius of surface 20 is -519.351, the
  patent text has -39.351. A digit is lost in the text. With this number the focal lengths at all
  positions and the printed focal length of the last group follow, and the image stays in one place.
- The table was read by an AI from the text of the patent and traced before it was taken.
