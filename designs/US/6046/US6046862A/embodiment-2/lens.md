# Zoom lens, 10 elements, 10 to 27.96 mm, f/2.5 to 2.7

- lens: US6046862A/embodiment-2
- source: US6046862A
- example: Embodiment 2, tables 3 and 4 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 10 to 27.96
- f_number: 2.5 to 2.7
- half_field_deg: 28 to 10.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Zoom lens system". It has 10
elements with spherical surfaces only. The focal length is 10 to 27.96 mm at f/2.5 to 2.7, with a
half field of 28 to 10.75 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 2.5 | 28 | 0.737 | 15.606 | 4.101 | 11.89661 |
| 2 | 27.96 | 2.7 | 10.75 | 12.342 | 4.003 | 2.973 | 13.02407 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.366 | 1.44 | 1.80518 / 25.46 | element 1 |
| 2 | 22.6 | 5.48 | 1.5168 / 64.2 | element 2 |
| 3 | 255.611 | 0.18 | air |  |
| 4 | 20.663 | 4 | 1.6968 / 55.46 | element 3 |
| 5 | 57.999 | d5 | air |  |
| 6 | 47.335 | 1.12 | 1.7725 / 49.62 | element 4 |
| 7 | 6.952 | 3.07 | air |  |
| 8 | -40.482 | 0.96 | 1.7725 / 49.62 | element 5 |
| 9 | 26.522 | 0.18 | air |  |
| 10 | 13.222 | 2.48 | 1.84666 / 23.78 | element 6 |
| 11 | 60.177 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 146.149 | 2.04 | 1.834 / 37.34 | element 7 |
| 14 | -20.105 | 0.18 | air |  |
| 15 | 9.606 | 3.39 | 1.6211 / 56.12 | element 8 |
| 16 | -46.227 | 0.18 | air |  |
| 17 | -26.973 | 4.32 | 1.84666 / 23.78 | element 9 |
| 18 | 9.102 | 0.8 | air |  |
| 19 | 57.696 | 2.32 | 1.72 / 50.34 | element 10 |
| 20 | -17.111 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.04 | printed | Embodiment 2, tables 3 and 4 in text.md |
| f_2 | focal length | position 2 | 27.96 | mm | 0.112 | printed | Embodiment 2, tables 3 and 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent has lost most of the refractive indices; only 1.80518 and all Abbe numbers
  are left. The indices are filled in from the glasses that have these Abbe numbers: 1.5168 (64.20),
  1.6968 (55.46), 1.7725 (49.62), 1.84666 (23.78), 1.834 (37.34), 1.72 (50.34). With them both
  printed focal lengths follow within 0.02 percent and the image stays in the same place.
- The glass of element 7 has the Abbe number 56.12, for which no common glass was found. Its index
  of 1.6211 is calculated from the printed focal length of 10.00 mm; the other one, 27.96 mm, and
  the unchanged place of the image confirm it.
- The table of spaces has lost the values of the middle setting (focal length 16.55 mm) but for d5 =
  6.406. Only the two ends are given here. The thickness of the plane plate in front of the image is
  lost as well; the plate is left out, and the last space is the paraxial focus in air.
- The table was read by an AI from the text of the patent and traced before it was taken.
