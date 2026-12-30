# Zoom lens, 15 elements, 36.22 to 101.35 mm, f/4

- lens: US4504124A/embodiment-1
- source: US4504124A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.22 to 101.35
- f_number: 4
- half_field_deg: 31 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 15 elements with
spherical surfaces only. The focal length is 36.22 to 101.35 mm at f/4, with a half field of 31 to
12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | half field (deg) | d6 | d14 | d20 | d28 |
|---|---|---|---|---|---|---|
| 1 | 36.22 | 31 | 0.6 | 16.09 | 9.74 | 48.03467 |
| 2 | 60.588 | not given | 12.71 | 8.95 | 4.77 | 60.28325 |
| 3 | 101.35 | 12 | 22.76 | 2.98 | 0.68 | 73.23525 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 335.0375 | 2.5 | 1.7552 / 27.51 | element 1 |
| 2 | 52.8911 | 1.5 | air |  |
| 3 | 54.215 | 7.8 | 1.6935 / 53.23 | element 2 |
| 4 | -233.8184 | 0.1 | air |  |
| 5 | 48.1453 | 5 | 1.58913 / 60.97 | element 3 |
| 6 | 146.3716 | d6 | air |  |
| 7 | 139.865 | 1.5 | 1.7725 / 49.66 | element 4 |
| 8 | 19.9502 | 2.6 | air |  |
| 9 | 41.791 | 3.5 | 1.76182 / 26.55 | element 5 |
| 10 | -35.8369 | 1.2 | 1.79952 / 42.24 | element 6 |
| 11 | 73.2466 | 1.9 | air |  |
| 12 | -33.4276 | 1.2 | 1.6935 / 50.81 | element 7 |
| 13 | 16.3996 | 3.5 | 1.834 / 37.16 | element 8 |
| 14 | 72.524 | d14 | air |  |
| 15 | 31.6103 | 4.1 | 1.57135 / 52.92 | element 9 |
| 16 | -43.9682 | 0.11 | air |  |
| 17 | 62.3577 | 2.4 | 1.6935 / 53.23 | element 10 |
| 18 | -129.6336 | 1.6 | air |  |
| 19 | -32.0711 | 1.2 | 1.78472 / 25.71 | element 11 |
| 20 | 972.6158 | d20 | air |  |
| 21 | 45.6347 | 3.4 | 1.6968 / 55.52 | element 12 |
| 22 | -54.2344 | 4.32 | air |  |
| 23 | -29.1283 | 1.2 | 1.8061 / 40.95 | element 13 |
| 24 | 42.1259 | 1.9 | air |  |
| 25 | -100.1755 | 3 | 1.6968 / 55.52 | element 14 |
| 26 | -27.4404 | 0.1 | air |  |
| 27 | 360.2235 | 2.7 | 1.6968 / 55.52 | element 15 |
| 28 | -64.9491 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.22 | mm | 0.145 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 60.588 | mm | 0.242 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 101.35 | mm | 0.405 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it is just in front of the third lens group, which begins with surface
  15.
- The table was read by an AI from the text of the patent and traced before it was taken.
