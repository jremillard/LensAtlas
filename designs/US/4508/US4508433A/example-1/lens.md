# Macro telephoto lens, 9 elements, 68.595 to 100 mm, f/4

- lens: US4508433A/example-1
- source: US4508433A
- example: EXAMPLE 1 in text.md
- type: macro telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 68.595 to 100
- f_number: 4
- half_field_deg: 6.175
- wavelength_um: 0.5876
- reading: AI

## Description

A macro telephoto lens by Canon Kabushiki Kaisha from the patent "Telephoto objective". It has 9
elements with spherical surfaces only. The focal length is 68.595 to 100 mm at f/4, with a half
field of 6.175 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | magnification | object distance | F-number | half field (deg) | d7 | d12 | d15 |
|---|---|---|---|---|---|---|---|---|
| 1 | 100 | 0 | inf | 4 | 6.175 | 5.2012 | 23.9514 | 57.92752 |
| 2 | 68.595 | -1 | 160.12802 | not given | not given | 43.7838 | 4.7219 | 57.92753 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.068 | 3.29 | 1.48749 / 70.1 | element 1 |
| 2 | -746.918 | 0.101 | air |  |
| 3 | 37.358 | 2.024 | 1.69895 / 30.1 | element 2 |
| 4 | 22.056 | 5.062 | 1.48749 / 70.1 | element 3 |
| 5 | 159.043 | 3.821 | air |  |
| 6 | 18.191 | 2.024 | 1.72342 / 38 | element 4 |
| 7 | 16.497 | d7 | air |  |
| 8 | -72.392 | 1.265 | 1.48749 / 70.1 | element 5 |
| 9 | 51.498 | 1.648 | air |  |
| 10 | -137.953 | 2.024 | 1.834 / 37.2 | element 6 |
| 11 | -35.673 | 1.012 | 1.48749 / 70.1 | element 7 |
| 12 | 48.844 | d12 | air |  |
| 13 | 127.841 | 1.265 | 1.80518 / 25.4 | element 8 |
| 14 | 53.848 | 2.024 | 1.6968 / 55.5 | element 9 |
| 15 | -73.034 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | EXAMPLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the diaphragm between the two movable groups, in the space behind surface 7. It
  keeps its distance from the film. Its place is not printed.
- The table prints the spaces D7 and D12 only for the magnification of 1. The object distance there,
  160.128, and the image distance, 57.9275, are calculated from the printed magnification.
- The spaces for infinity are not printed. They are calculated from three facts of the text: the
  focal length is 100, the last group stays in its place, and the image too. The result, D7 = 5.201
  and D12 = 23.951, means that the first group moves forward by 19.35 and the second backward by
  19.23, which fits the claim that the ratio of these movements is between 0.7 and 1.4, and the rays
  meet within 0.03.
- The table was read by an AI from the text of the patent and traced before it was taken.
