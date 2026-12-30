# Wide-angle zoom lens, 13 elements, 20 to 28 mm, f/4

- lens: US4447135A/embodiment-2
- source: US4447135A
- example: Embodiment 2 in text.md
- type: wide-angle zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 20 to 28
- f_number: 4
- half_field_deg: 47 to 37.5
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has
13 elements with spherical surfaces only. The focal length is 20 to 28 mm at f/4, with a half field
of 47 to 37.5 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 17. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d24 |
|---|---|---|---|---|---|
| 1 | 20 | 4 | 47 | 9.24 | 36.33564 |
| 2 | 28 | 4 | 37.5 | 1 | 43.91195 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.83 | 7 | 1.6031 / 60.7 | element 1 |
| 2 | 146.93 | 0.2 | air |  |
| 3 | 36.34 | 1.5 | 1.7725 / 49.8 | element 2 |
| 4 | 14.78 | 12 | air |  |
| 5 | 691.03 | 1.5 | 1.7545 / 51.6 | element 3 |
| 6 | 22.5 | 3.5 | air |  |
| 7 | -1130.81 | 2 | 1.7106 / 43.3 | element 4 |
| 8 | -100.57 | 1 | 1.6405 / 60.1 | element 5 |
| 9 | 75.01 | 0.15 | air |  |
| 10 | 25.69 | 3 | 1.7174 / 29.4 | element 6 |
| 11 | 98.99 | d11 | air |  |
| 12 | 221.86 | 1.5 | 1.5176 / 53.5 | element 7 |
| 13 | -76.93 | 0.1 | air |  |
| 14 | 29.4 | 2 | 1.5176 / 53.5 | element 8 |
| 15 | 854.04 | 0.1 | air |  |
| 16 | 17.24 | 2 | 1.5176 / 53.5 | element 9 |
| 17 | 103.13 | 3.29 | air |  |
| 18 | -27.45 | 2 | 1.8052 / 25.4 | element 10 |
| 19 | -25.61 | 0.8 | 1.7569 / 29.7 | element 11 |
| 20 | 20.55 | 2.03 | air |  |
| 21 | -112.1 | 1.5 | 1.5168 / 64.1 | element 12 |
| 22 | -21.36 | 0.1 | air |  |
| 23 | 73.05 | 2.55 | 1.5168 / 64.1 | element 13 |
| 24 | -19.53 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20 | mm | 0.6 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 28 | mm | 0.6 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The second space behind surface 11 is printed with a dash in front of it, "-1.50" and "-1.00" in
  the text: the dash means "to". With it the focal length at the long end is 28.01 (printed 28).
- The space d_4 changes for focusing. The table gives it for infinity.
- The table gives only the two ends of the zoom range, and no place for the diaphragm.
- At the short end the table gives 20.50, printed 20.
- The table was read by an AI from the text of the patent and traced before it was taken.
