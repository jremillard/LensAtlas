# Zoom lens, 10 elements, 10 to 27.97 mm, f/2.5 to 2.7

- lens: US6046862A/embodiment-1
- source: US6046862A
- example: Embodiment 1, tables 1 and 2 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 10 to 27.97
- f_number: 2.5 to 2.7
- half_field_deg: 28 to 10.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Zoom lens system". It has 10
elements with spherical surfaces only. The focal length is 10 to 27.97 mm at f/2.5 to 2.7, with a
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
| 1 | 10 | 2.5 | 28 | 0.737 | 15.268 | 3.645 | 12.45834 |
| 2 | 27.97 | 2.7 | 10.75 | 12.003 | 4.006 | 2.526 | 13.572 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.374 | 1.44 | 1.80518 / 25.46 | element 1 |
| 2 | 22.493 | 5.53 | 1.5168 / 64.2 | element 2 |
| 3 | 281.246 | 0.18 | air |  |
| 4 | 20.02 | 4.01 | 1.6968 / 55.46 | element 3 |
| 5 | 52.841 | d5 | air |  |
| 6 | 42.684 | 1.12 | 1.7725 / 49.62 | element 4 |
| 7 | 6.748 | 3.06 | air |  |
| 8 | -34.532 | 0.96 | 1.7725 / 49.62 | element 5 |
| 9 | 26.036 | 0.18 | air |  |
| 10 | 13.229 | 2.47 | 1.84666 / 23.78 | element 6 |
| 11 | 73.189 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -448.124 | 2 | 1.834 / 37.34 | element 7 |
| 14 | -18.789 | 0.18 | air |  |
| 15 | 10.149 | 3.16 | 1.6968 / 55.46 | element 8 |
| 16 | -61.568 | 0.18 | air |  |
| 17 | -28.96 | 4.33 | 1.84666 / 23.78 | element 9 |
| 18 | 9.488 | 0.79 | air |  |
| 19 | 57.872 | 2.35 | 1.72 / 50.34 | element 10 |
| 20 | -17.112 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.04 | printed | Embodiment 1, tables 1 and 2 in text.md |
| f_2 | focal length | position 2 | 27.97 | mm | 0.112 | printed | Embodiment 1, tables 1 and 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent has lost most of the refractive indices; only 1.80518 and all Abbe numbers
  are left. The indices are filled in from the glasses that have these Abbe numbers: 1.5168 (64.20),
  1.6968 (55.46), 1.7725 (49.62), 1.84666 (23.78), 1.834 (37.34), 1.72 (50.34). With them both
  printed focal lengths follow within 0.02 percent and the image stays in the same place.
- The table of spaces has lost the values of the middle setting (focal length 16.55 mm) but for d5 =
  6.220. Only the two ends are given here. The thickness of the plane plate in front of the image is
  lost as well; the plate is left out, and the last space is the paraxial focus in air.
- The table was read by an AI from the text of the patent and traced before it was taken.
