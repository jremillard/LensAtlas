# Zoom lens, 15 elements, 36.1 to 102 mm, f/3.6

- lens: US4576443A/example-3
- source: US4576443A
- example: Example 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.1 to 102
- f_number: 3.6
- half_field_deg: 32.4 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens with high variable
power ratio including wide-angle capability". It has 15 elements with spherical surfaces only. The
focal length is 36.1 to 102 mm at f/3.6, with a half field of 32.4 to 11.7 degrees. The table gives
2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 36.1 | 3.6 | 32.4 | 1.32 | 27.38 | 3.8 | 38.315999 |
| 2 | 102 | 3.6 | 11.7 | 25.29 | 3.4 | 3.4 | 48.416771 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.34 | 2.8 | 1.80518 / 25.4 | element 1 |
| 2 | 44.722 | 9.1 | 1.6968 / 55.5 | element 2 |
| 3 | 320.498 | 0.1 | air |  |
| 4 | 60.691 | 5.3 | 1.757 / 47.9 | element 3 |
| 5 | 273.8 | d5 | air |  |
| 6 | 626.88 | 1.7 | 1.83481 / 42.7 | element 4 |
| 7 | 25.5 | 3.15 | air |  |
| 8 | 66.838 | 1.5 | 1.7725 / 49.6 | element 5 |
| 9 | 22.065 | 5.15 | air |  |
| 10 | -43.35 | 1.3 | 1.6968 / 55.5 | element 6 |
| 11 | 685 | 0.1 | air |  |
| 12 | 42.9 | 3.3 | 1.80518 / 25.4 | element 7 |
| 13 | -110.5 | d13 | air |  |
| 14 | 30.186 | 3.25 | 1.8061 / 40.9 | element 8 |
| 15 | 145 | 0.1 | air |  |
| 16 | 26.325 | 3.4 | 1.6968 / 55.5 | element 9 |
| 17 | 119.28 | 2.3 | air |  |
| 18 | -73.4 | 1.35 | 1.80518 / 25.4 | element 10 |
| 19 | 57.377 | 4.72 | air |  |
| 20 | 66.3 | 1.25 | 1.834 / 37.2 | element 11 |
| 21 | 17.35 | 6 | 1.48749 / 70.1 | element 12 |
| 22 | -51.024 | d22 | air |  |
| 23 | -389.5 | 4 | 1.65128 / 38.3 | element 13 |
| 24 | -23.725 | 4.46 | air |  |
| 25 | -17.35 | 1.7 | 1.834 / 37.2 | element 14 |
| 26 | -77.48 | 0.1 | air |  |
| 27 | 60.691 | 3.55 | 1.65844 / 50.9 | element 15 |
| 28 | -180.812 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.1 | mm | 0.144 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.22 | mm | 0.153 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 102 | mm | 0.408 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.22 | mm | 0.153 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 48.4168). The
  patent means something else, or the number was misread.
