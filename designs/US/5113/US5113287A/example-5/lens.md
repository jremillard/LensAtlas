# Zoom lens, 9 elements, 39.11 to 83 mm, f/3.2 to 6.95

- lens: US5113287A/example-5
- source: US5113287A
- example: Numerical Example 5 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.11 to 83
- f_number: 3.2 to 6.95
- half_field_deg: 28.95 to 14.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens with positive power front
lens group and negative power rear lens group". It has 9 elements with spherical surfaces only. The
focal length is 39.11 to 83 mm at f/3.2 to 6.95, with a half field of 28.95 to 14.6 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d18 |
|---|---|---|---|---|---|
| 1 | 39.11 | 3.2 | 28.95 | 12.78 | 7.492338 |
| 2 | 56.66 | not given | not given | 6.59 | 24.35473 |
| 3 | 83 | 6.95 | 14.6 | 2.22 | 49.63423 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.88 | 2.16 | 1.68893 / 31.1 | element 1 |
| 2 | 52.26 | 1.92 | air |  |
| 3 | -19.53 | 5 | 1.834 / 37.2 | element 2 |
| 4 | 19.53 | 3.1 | 1.51633 / 64.1 | element 3 |
| 5 | -38.66 | 0.35 | air |  |
| 6 | 82.89 | 2.67 | 1.58913 / 61.2 | element 4 |
| 7 | -23.9 | 0.15 | air |  |
| 8 | 195.42 | 2.3 | 1.58913 / 61.2 | element 5 |
| 9 | -32.86 | 1.2 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -58.33 | 3 | 1.62004 / 36.3 | element 6 |
| 12 | -20.71 | 3.16 | air |  |
| 13 | -17.92 | 1.1 | 1.6968 / 55.5 | element 7 |
| 14 | -191.67 | 1.65 | air |  |
| 15 | -32.64 | 1.5 | 1.60311 / 60.7 | element 8 |
| 16 | -47.65 | 1.93 | air |  |
| 17 | -23.01 | 1.3 | 1.6968 / 55.5 | element 9 |
| 18 | -52.15 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.11 | mm | 0.156 | printed | Numerical Example 5 in text.md |
| f_2 | focal length | position 2 | 56.66 | mm | 0.227 | printed | Numerical Example 5 in text.md |
| f_3 | focal length | position 3 | 83 | mm | 0.332 | printed | Numerical Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: radius 12 is printed as -20.17 and taken as -20.71, two digits exchanged. With
  it all three focal lengths follow within 0.06 %; as printed, they are up to 7 % off.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.023 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
