# Zoom lens, 10 elements, 36.527 to 68.917 mm, f/3.5

- lens: US4653872A/embodiment-5
- source: US4653872A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.527 to 68.917
- f_number: 3.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Athermalized zoom lens system". It has 10
elements with spherical surfaces only. The focal length is 36.527 to 68.917 mm at f/3.5. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d8 | d19 |
|---|---|---|---|---|
| 1 | 36.527 | 3.5 | 34.338 | 48.30193 |
| 2 | 49.939 | 3.5 | 15.595 | 57.80177 |
| 3 | 68.917 | 3.5 | 1.538 | 71.2443 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.533 | 8.2 | 1.4911 / 57.6 | element 1 |
| 2 | 293.759 | 0.7 | air |  |
| 3 | 140.24 | 1.5 | 1.4911 / 57.6 | element 2 |
| 4 | 22.775 | 7 | air |  |
| 5 | -175.452 | 1.5 | 1.4911 / 57.6 | element 3 |
| 6 | 32.226 | 5.7 | air |  |
| 7 | 33.139 | 3.9 | 1.5914 / 31 | element 4 |
| 8 | 89.304 | d8 | air |  |
| 9 | 49.613 | 6.5 | 1.5014 / 56.5 | element 5 |
| 10 | -28.258 | 1 | 1.5914 / 31 | element 6 |
| 11 | -123.425 | 0.1 | air |  |
| 12 | 30.907 | 3.5 | 1.4911 / 57.6 | element 7 |
| 13 | 188.671 | 0.1 | air |  |
| 14 | 22.455 | 2.5 | 1.6583 / 57.3 | element 8 |
| 15 | 39.238 | 4 | air |  |
| 16 | 209.734 | 1 | 1.7234 / 38 | element 9 |
| 17 | 18.146 | 5.2 | air |  |
| 18 | 106.97 | 3.8 | 1.4911 / 57.6 | element 10 |
| 19 | -35.294 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_3 | paraxial focus from the last surface | position 3 | 71.265 | mm | 0.05 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths, 35, 51 and 70 mm, are rounded nominal values. The table gives 36.53,
  49.94 and 68.92 mm; these are used here.
- The printed back focal distances, 38.465, 57.208 and 71.265 mm, assume a lens of constant length.
  The image is there only at the last position (71.24); at the others the table gives 48.30 and
  57.80 mm.
- The largest image height is 21.6.
- The table was read by an AI from the text of the patent and traced before it was taken.
