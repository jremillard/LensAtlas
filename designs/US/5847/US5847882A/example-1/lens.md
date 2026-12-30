# Zoom lens, 16 elements, 1 to 19.57 mm, f/1.85 to 3.59

- lens: US5847882A/example-1
- source: US5847882A
- example: Example 1 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 19.57
- f_number: 1.85 to 3.59
- half_field_deg: 33.75 to 1.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focusing zoom lens". It has 16 elements
with spherical surfaces only. The focal length is 1 to 19.57 mm at f/1.85 to 3.59, with a half field
of 33.75 to 1.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d23 | d25 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 33.75 | 0.25 | 6.23 | 0.32 | 2.75 | 1.228589 |
| 2 | 7.74 | not given | not given | 4.74 | 1.74 | 2.31 | 0.76 | 1.250539 |
| 3 | 19.57 | 3.59 | 1.95 | 6.01 | 0.47 | 1.06 | 2.01 | 1.241827 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.101 | 0.33 | 1.846659 / 23.8 | element 1 |
| 2 | 6.721 | 0.29 | air |  |
| 3 | 9.49 | 0.95 | 1.603112 / 60.7 | element 2 |
| 4 | -89.131 | 0.05 | air |  |
| 5 | 5.414 | 1.06 | 1.603112 / 60.7 | element 3 |
| 6 | 88.678 | d6 | air |  |
| 7 | 25.128 | 0.16 | 1.882997 / 40.8 | element 4 |
| 8 | 1.503 | 0.51 | air |  |
| 9 | -4.687 | 0.16 | 1.834807 / 42.7 | element 5 |
| 10 | 2.719 | 0.27 | air |  |
| 11 | 3.171 | 0.61 | 1.846659 / 23.8 | element 6 |
| 12 | -7.254 | 0.02 | air |  |
| 13 | -11.421 | 0.16 | 1.772499 / 49.6 | element 7 |
| 14 | 16.005 | d14 | air |  |
| 15 | infinity | 0.46 | air | stop |
| 16 | 7.963 | 0.89 | 1.603112 / 60.7 | element 8 |
| 17 | -4.826 | 0.05 | air |  |
| 18 | 3.208 | 0.81 | 1.603112 / 60.7 | element 9 |
| 19 | -11.955 | 0.07 | air |  |
| 20 | -6.226 | 0.27 | 1.834 / 37.2 | element 10 |
| 21 | 2.723 | 0.06 | air |  |
| 22 | 3.15 | 0.69 | 1.603112 / 60.7 | element 11 |
| 23 | -5.406 | d23 | air |  |
| 24 | -5.28 | 0.19 | 1.772499 / 49.6 | element 12 |
| 25 | 5.174 | d25 | air |  |
| 26 | 20.183 | 0.82 | 1.603112 / 60.7 | element 13 |
| 27 | -4.42 | 0.05 | air |  |
| 28 | 3.072 | 0.19 | 1.846659 / 23.8 | element 14 |
| 29 | 2.09 | 0.15 | air |  |
| 30 | 2.222 | 0.82 | 1.51633 / 64.2 | element 15 |
| 31 | -29.049 | 0.55 | air |  |
| 32 | infinity | 1.18 | 1.51633 / 64.2 | face plate or filter, element 16 |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.00497 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 7.74 | mm | 0.0385 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 19.57 | mm | 0.0973 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 20 is printed as 6.226. It is taken as -6.226 (Example 2 has -6.103): only so do the focal
  lengths follow, within 0.5 %.
- The patent gives all lengths relative to the shortest focal length.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0042 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
