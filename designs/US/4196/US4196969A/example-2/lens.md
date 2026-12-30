# Zoom lens, 12 elements, 100 to 195 mm, f/5.6

- lens: US4196969A/example-2
- source: US4196969A
- example: EXAMPLE 2 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 195
- f_number: 5.6
- half_field_deg: 24.06 to 12.64
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens having a small
distortion aberration". It has 12 elements with spherical surfaces only. The focal length is 100 to
195 mm at f/5.6, with a half field of 24.06 to 12.64 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 6.20 behind surface 14, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d18 | d24 |
|---|---|---|---|---|---|---|
| 1 | 100 | 5.6 | 24.06 | 60.41 | 11.73 | 83.58072 |
| 2 | 150 | 5.6 | not given | 20.3 | 6.3 | 122.7239 |
| 3 | 195 | 5.6 | 12.64 | 1.02 | 3.7 | 155.3176 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 224.091 | 3.61 | 1.834 / 37.2 | element 1 |
| 2 | 52.831 | 11.96 | air |  |
| 3 | -631.977 | 2.93 | 1.72916 / 54.7 | element 2 |
| 4 | 630.769 | 3.05 | air |  |
| 5 | 77.073 | 6.44 | 1.80518 / 25.4 | element 3 |
| 6 | 208.593 | d6 | air |  |
| 7 | 85.176 | 6.15 | 1.64 / 60.1 | element 4 |
| 8 | 528.837 | 0.12 | air |  |
| 9 | 59.403 | 5.46 | 1.6968 / 55.5 | element 5 |
| 10 | 120.931 | 0.12 | air |  |
| 11 | 42.802 | 5.07 | 1.51633 / 64.1 | element 6 |
| 12 | 65.623 | 10.07 | air |  |
| 13 | 192.384 | 2.44 | 1.80518 / 25.4 | element 7 |
| 14 | 35.021 | 7.51 | air |  |
| 15 | 247.823 | 3.9 | 1.51821 / 65 | element 8 |
| 16 | -126.779 | 0.12 | air |  |
| 17 | 64.027 | 3.9 | 1.51821 / 65 | element 9 |
| 18 | 377.138 | d18 | air |  |
| 19 | 2820.048 | 3.71 | 1.5927 / 35.3 | element 10 |
| 20 | -71.466 | 2.43 | air |  |
| 21 | -82.822 | 1.95 | 1.64 / 60.1 | element 11 |
| 22 | 35.594 | 1.17 | air |  |
| 23 | 39.03 | 3.71 | 1.72916 / 54.7 | element 12 |
| 24 | 105.609 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | EXAMPLE 2 in text.md |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | EXAMPLE 2 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | EXAMPLE 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space behind surface 7 is printed as 6015. Used here: 6.15. With it all three focal lengths
  fit within 0.02 %.
- A second diaphragm lies 3.00 behind the last surface and moves along. It is left out here.
- The table was read by an AI from the text of the patent and traced before it was taken.
