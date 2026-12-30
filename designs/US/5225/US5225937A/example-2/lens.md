# Zoom lens, 14 elements, 1 to 7.5 mm, f/2.07 to 2.7

- lens: US5225937A/example-2
- source: US5225937A
- example: Example 2 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.5
- f_number: 2.07 to 2.7
- half_field_deg: 25.4 to 3.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 1 to 7.5 mm at f/2.07 to 2.7, with a half field of 25.4 to 3.65
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.07 | 25.4 | 0.11 | 2.27 | 0.18 | 0.6693976 |
| 2 | 2.4 | not given | not given | 1.29 | 0.71 | 0.56 | 0.6722732 |
| 3 | 7.5 | 2.7 | 3.65 | 2.1 | 0.35 | 0.12 | 0.6480186 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.244 | 0.1582 | 1.80518 / 25.4 | element 1 |
| 2 | 3.189 | 0.7232 | 1.51633 / 64.1 | element 2 |
| 3 | -7.262 | 0.0226 | air |  |
| 4 | 2.653 | 0.3842 | 1.6968 / 55.5 | element 3 |
| 5 | 8.741 | d5 | air |  |
| 6 | 5.67 | 0.0791 | 1.7725 / 49.6 | element 4 |
| 7 | 1.038 | 0.3386 | air |  |
| 8 | -1.258 | 0.0791 | 1.6968 / 55.5 | element 5 |
| 9 | 1.258 | 0.2938 | 1.84666 / 23.9 | element 6 |
| 10 | 25.443 | d10 | air |  |
| 11 | -2.426 | 0.0904 | 1.6968 / 55.5 | element 7 |
| 12 | -17.306 | d12 | air |  |
| 13 | 5.417 | 0.3277 | 1.65844 / 50.9 | element 8 |
| 14 | -2.422 | 0.1695 | air |  |
| 15 | infinity | 0.2034 | air | stop |
| 16 | 3.137 | 0.3164 | 1.62374 / 47.1 | element 9 |
| 17 | -5.485 | 0.1028 | air |  |
| 18 | -2.097 | 0.1017 | 1.84666 / 23.9 | element 10 |
| 19 | -36.647 | 0.0169 | air |  |
| 20 | 2.519 | 0.2938 | 1.63854 / 55.4 | element 11 |
| 21 | -7.3 | 1.5284 | air |  |
| 22 | 98.119 | 0.0791 | 1.834 / 37.2 | element 12 |
| 23 | 1.287 | 0.0882 | air |  |
| 24 | 3.99 | 0.2147 | 1.51633 / 64.1 | element 13 |
| 25 | -2.868 | 0.0169 | air |  |
| 26 | 1.291 | 0.2938 | 1.57099 / 50.8 | element 14 |
| 27 | 108.96 | 0.565 | air |  |
| 28 | infinity | 0.678 | 1.51633 / 64.1 | filter or cover plate |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 2.4 | mm | 0.0096 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 7.5 | mm | 0.03 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces are printed with two decimals for a focal length of 1. The calculated focal lengths
  differ from the printed ones by up to 2.8 % for that reason.
- The table was read by an AI from the text of the patent and traced before it was taken.
