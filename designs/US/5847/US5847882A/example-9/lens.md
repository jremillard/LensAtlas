# Zoom lens, 15 elements, 1 to 19.87 mm, f/1.65 to 3.69

- lens: US5847882A/example-9
- source: US5847882A
- example: Example 9 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 19.87
- f_number: 1.65 to 3.69
- half_field_deg: 31.05 to 1.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focusing zoom lens". It has 15 elements
with spherical surfaces only. The focal length is 1 to 19.87 mm at f/1.65 to 3.69, with a half field
of 31.05 to 1.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d21 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 31.05 | 0.22 | 6.68 | 0.52 | 2.99 | 1.091967 |
| 2 | 7.94 | not given | not given | 5.2 | 1.7 | 2.49 | 1.02 | 1.088319 |
| 3 | 19.87 | 3.69 | 1.75 | 6.61 | 0.29 | 0.5 | 3.01 | 1.080882 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.601 | 0.29 | 1.846659 / 23.8 | element 1 |
| 2 | 8.134 | 0.1 | air |  |
| 3 | 9.961 | 0.81 | 1.603112 / 60.7 | element 2 |
| 4 | -30.879 | 0.05 | air |  |
| 5 | 5.593 | 0.81 | 1.603112 / 60.7 | element 3 |
| 6 | 24.342 | d6 | air |  |
| 7 | 9.547 | 0.15 | 1.882997 / 40.8 | element 4 |
| 8 | 1.497 | 0.53 | air |  |
| 9 | -2.051 | 0.15 | 1.804 / 46.6 | element 5 |
| 10 | 5.74 | 0.21 | air |  |
| 11 | 5.624 | 0.44 | 1.846659 / 23.8 | element 6 |
| 12 | -5.624 | d12 | air |  |
| 13 | infinity | 0.32 | air | stop |
| 14 | 400.612 | 0.64 | 1.719995 / 50.3 | element 7 |
| 15 | -4.836 | 0.05 | air |  |
| 16 | 6.637 | 1.18 | 1.719995 / 50.3 | element 8 |
| 17 | -2.477 | 0.17 | 1.846659 / 23.8 | element 9 |
| 18 | -8.179 | d18 | air |  |
| 19 | -3.442 | 0.49 | 1.846659 / 23.8 | element 10 |
| 20 | -2.129 | 0.17 | 1.603112 / 60.7 | element 11 |
| 21 | 6.542 | d21 | air |  |
| 22 | 8.308 | 0.69 | 1.51633 / 64.2 | element 12 |
| 23 | -4.31 | 0.05 | air |  |
| 24 | 2.95 | 0.15 | 1.846659 / 23.8 | element 13 |
| 25 | 1.46 | 1.08 | 1.517417 / 52.4 | element 14 |
| 26 | -35.689 | 0.49 | air |  |
| 27 | infinity | 0.91 | 1.51633 / 64.2 | face plate or filter, element 15 |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 9 in text.md |
| f_2 | focal length | position 2 | 7.94 | mm | 0.0318 | printed | Example 9 in text.md |
| f_3 | focal length | position 3 | 19.87 | mm | 0.0795 | printed | Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 17 is printed as 2.477. It is taken as -2.477 (Example 13 has -2.456): only so do the focal
  lengths follow, within 0.3 %.
- The patent gives all lengths relative to the shortest focal length.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.00054 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
