# Telephoto lens, 5 elements, 100 mm, f/3.5

- lens: US4134645A/example-3
- source: US4134645A
- example: Example 3 in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 8.2
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Miniaturized telephoto
camera lens". It has 5 elements with spherical surfaces only. The focal length is 100 mm at f/3.5,
with a half field of 8.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.81 | 3.54 | 1.51112 / 60.5 | element 1 |
| 2 | 428.55 | 1.41 | air |  |
| 3 | -145.86 | 1.33 | 1.80518 / 25.4 | element 2 |
| 4 | 118.64 | 0.07 | air |  |
| 5 | 20.57 | 3.87 | 1.51633 / 64.1 | element 3 |
| 6 | 45.19 | 23.99 | air |  |
| 7 | 27.41 | 1.21 | 1.72825 / 28.5 | element 4 |
| 8 | 55.22 | 2.72 | air |  |
| 9 | -15.87 | 0.8 | 1.6516 / 58.6 | element 5 |
| 10 | -67.11 | 40.4 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 3 in text.md |
| bf | paraxial focus from the last surface |  | 40.4 | mm | 0.05 | printed | Example 3 in text.md |
| f_a | focal length of the group of lenses 1 to 3 | surfaces 1 to 6 | 62.6 | mm | 0.05 | printed | F_1.2.3 in text.md |
| f_b | focal length of the group of lenses 1 to 4 | surfaces 1 to 8 | 43.89 | mm | 0.05 | printed | F_1.2.3.4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not say where the diaphragm is.
- The table was read by an AI from the text of the patent and traced before it was taken.
