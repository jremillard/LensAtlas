# Wide-angle zoom lens, 13 elements, 24 to 35 mm, f/3.5

- lens: US4447135A/embodiment-1
- source: US4447135A
- example: Embodiment 1 in text.md
- type: wide-angle zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 24 to 35
- f_number: 3.5
- half_field_deg: 42 to 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has
13 elements with spherical surfaces only. The focal length is 24 to 35 mm at f/3.5, with a half
field of 42 to 31.5 degrees. The table gives 2 positions.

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
| 1 | 24 | 3.5 | 42 | 13.33 | 36.97644 |
| 2 | 35 | 3.5 | 31.5 | 1.5 | 47.81633 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.01 | 6 | 1.6031 / 60.7 | element 1 |
| 2 | 244.99 | 0.2 | air |  |
| 3 | 50.03 | 1.5 | 1.7725 / 49.8 | element 2 |
| 4 | 18.04 | 12 | air |  |
| 5 | 691.03 | 1.5 | 1.7545 / 51.6 | element 3 |
| 6 | 32.39 | 3.5 | air |  |
| 7 | 111.3 | 4 | 1.7106 / 43.3 | element 4 |
| 8 | -93.67 | 1 | 1.6405 / 60.1 | element 5 |
| 9 | 70.1 | 2.5 | air |  |
| 10 | 32.38 | 3 | 1.7174 / 29.4 | element 6 |
| 11 | 64.64 | d11 | air |  |
| 12 | 75.56 | 2.5 | 1.5173 / 69.4 | element 7 |
| 13 | -96.23 | 0.1 | air |  |
| 14 | 21.9 | 3.36 | 1.5173 / 69.4 | element 8 |
| 15 | 301.11 | 0.1 | air |  |
| 16 | 24.01 | 2 | 1.5173 / 69.4 | element 9 |
| 17 | 51.82 | 5.29 | air |  |
| 18 | -52.25 | 2 | 1.8052 / 25.4 | element 10 |
| 19 | -24.83 | 0.8 | 1.7569 / 29.7 | element 11 |
| 20 | 18.78 | 2.03 | air |  |
| 21 | -69.23 | 2 | 1.5168 / 64.1 | element 12 |
| 22 | -22.6 | 0.1 | air |  |
| 23 | 38.07 | 2.3 | 1.5168 / 64.1 | element 13 |
| 24 | -55.97 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24 | mm | 0.096 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The second space behind surface 11 is printed with a dash in front of it, "-1.50" and "-1.00" in
  the text: the dash means "to". With it the focal length at the long end is 35.02 (printed 35).
- The space d_4 changes for focusing. The table gives it for infinity.
- The table gives only the two ends of the zoom range, and no place for the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
