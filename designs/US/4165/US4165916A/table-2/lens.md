# Camera lens, 6 elements, 1 mm, f/2.8

- lens: US4165916A/table-2
- source: US4165916A
- example: Table 2 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 12
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Objective lens system with close
object focusing aberration correction". It has 6 elements with spherical surfaces only. The focal
length is 1 mm at f/2.8, with a half field of 12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.484 | 0.072 | 1.6661 / 47.9 | element 1 |
| 2 | -6.382 | 0.114 | air |  |
| 3 | -0.638 | 0.024 | 1.6741 / 31.9 | element 2 |
| 4 | 0.465 | 0.092 | air |  |
| 5 | -0.794 | 0.024 | 1.5821 / 42 | element 3 |
| 6 | 0.383 | 0.096 | 1.658 / 51.4 | element 4 |
| 7 | -0.552 | 0.011 | air |  |
| 8 | 3.105 | 0.05 | 1.6661 / 47.9 | element 5 |
| 9 | -0.776 | 0.05 | air |  |
| 10 | -0.456 | 0.03 | 1.6661 / 47.9 | element 6 |
| 11 | -0.491 | 0.81 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.0051 | printed | Table 2 in text.md |
| bf | paraxial focus from the last surface |  | 0.81 | mm | 0.009 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radii are printed with three digits; the table gives a focal length of 0.9956 and an image
  distance of 0.802.
- The table was read by an AI from the text of the patent and traced before it was taken.
