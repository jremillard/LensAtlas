# Zoom lens, 15 elements, 1 to 5.955 mm, f/1.45

- lens: US4525036A/example-13
- source: US4525036A
- example: Example 13 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.955
- f_number: 1.45
- half_field_deg: 25.95 to 4.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Tokyo Shibaura Denki Kabushiki Kaisha from the patent "Zoom lens". It has 15 elements
with spherical surfaces only. The focal length is 1 to 5.955 mm at f/1.45, with a half field of
25.95 to 4.65 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.45 | 25.95 | 0.039 | 3.044 | 0.421 | 0.01943354 |
| 2 | 2.849 | 1.45 | not given | 1.986 | 0.814 | 0.704 | 0.0204081 |
| 3 | 5.955 | 1.45 | 4.65 | 2.817 | 0.308 | 0.379 | 0.02280719 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.882 | 0.235 | 1.80518 / 25.4 | element 1 |
| 2 | 4.265 | 0.881 | 1.51633 / 64.1 | element 2 |
| 3 | -14.528 | 0.021 | air |  |
| 4 | 3.995 | 0.54 | 1.60311 / 60.7 | element 3 |
| 5 | 23.002 | d5 | air |  |
| 6 | 13.164 | 0.106 | 1.7725 / 49.6 | element 4 |
| 7 | 1.731 | 0.389 | air |  |
| 8 | -2.134 | 0.097 | 1.6968 / 55.5 | element 5 |
| 9 | 1.901 | 0.283 | 1.84666 / 23.9 | element 6 |
| 10 | 20.751 | d10 | air |  |
| 11 | -2.459 | 0.097 | 1.6968 / 55.5 | element 7 |
| 12 | -32.577 | d12 | air |  |
| 13 | infinity | 0.115 | air | stop |
| 14 | 8.256 | 0.487 | 1.63854 / 55.4 | element 8 |
| 15 | -2.426 | 0.097 | air |  |
| 16 | 3.351 | 0.398 | 1.60311 / 60.7 | element 9 |
| 17 | -9.263 | 0.18 | air |  |
| 18 | -2.525 | 0.124 | 1.84666 / 23.9 | element 10 |
| 19 | -8.939 | 0.013 | air |  |
| 20 | 1.71 | 0.531 | 1.60311 / 60.7 | element 11 |
| 21 | 62.96 | 0.892 | air |  |
| 22 | -13.343 | 0.08 | 1.834 / 37.2 | element 12 |
| 23 | 1.093 | 0.164 | air |  |
| 24 | 7.299 | 0.221 | 1.51633 / 64.1 | element 13 |
| 25 | -2.476 | 0.013 | air |  |
| 26 | 1.279 | 0.389 | 1.51633 / 64.1 | element 14 |
| 27 | -7.689 | 0.796 | air |  |
| 28 | infinity | 0.737 | 1.51633 / 64.1 | element 15 |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 13 in text.md |
| f_2 | focal length | position 2 | 2.849 | mm | 0.0114 | printed | Example 13 in text.md |
| f_3 | focal length | position 3 | 5.955 | mm | 0.0238 | printed | Example 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed back focus 0.015 is behind the glass block; the table gives 0.019 to 0.023, which
  rounded numbers can explain (the depth of focus at F/1.45 is of this size).
- The radius of surface 14 is printed as -2.246 (surface 15 here, because the stop is counted). It
  gives focal lengths of 0.967, 2.757 and 5.766. With -2.426, two digits exchanged, the printed
  focal lengths and back focus follow and the rays are twice as sharp.
- The patent puts the stop 0.115 in front of its surface 13; the stop is surface 13 here.
- The table was read by an AI from the text of the patent and traced before it was taken.
