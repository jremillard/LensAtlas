# Zoom lens, 15 elements, 36.1 to 102 mm, f/3.6

- lens: US4576443A/example-5
- source: US4576443A
- example: Example 5, in text.md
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

| position | focal length | F-number | half field (deg) | d5 | d13 | d15 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 36.1 | 3.6 | 32.4 | 1.25 | 19.63 | 10.38 | 38.381197 |
| 2 | 102 | 3.6 | 11.7 | 27.47 | 2.93 | 0.87 | 47.887132 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.945 | 2.5 | 1.80518 / 25.4 | element 1 |
| 2 | 48.739 | 8.8 | 1.6968 / 55.5 | element 2 |
| 3 | 273.913 | 0.1 | air |  |
| 4 | 56.271 | 5.9 | 1.757 / 47.9 | element 3 |
| 5 | 241.305 | d5 | air |  |
| 6 | 661.8 | 1.7 | 1.83481 / 42.7 | element 4 |
| 7 | 24.79 | 2.1 | air |  |
| 8 | 36.48 | 1.5 | 1.7725 / 49.6 | element 5 |
| 9 | 20.416 | 4.97 | air |  |
| 10 | -47.422 | 1.3 | 1.72916 / 54.7 | element 6 |
| 11 | 68.295 | 0.15 | air |  |
| 12 | 37.22 | 3.4 | 1.80518 / 25.4 | element 7 |
| 13 | -139.702 | d13 | air |  |
| 14 | 67.622 | 2.7 | 1.6968 / 55.5 | element 8 |
| 15 | -431.361 | d15 | air |  |
| 16 | 21.429 | 4.6 | 1.8061 / 40.9 | element 9 |
| 17 | 201.578 | 2.13 | air |  |
| 18 | -71.266 | 1.35 | 1.80518 / 25.4 | element 10 |
| 19 | 41.798 | 1.86 | air |  |
| 20 | 41.455 | 1.25 | 1.834 / 37.2 | element 11 |
| 21 | 18.156 | 6 | 1.48749 / 70.1 | element 12 |
| 22 | -55.891 | 5.76 | air |  |
| 23 | -181.534 | 4.2 | 1.65128 / 38.3 | element 13 |
| 24 | -23.212 | 3.61 | air |  |
| 25 | -16.047 | 1.5 | 1.834 / 37.2 | element 14 |
| 26 | -56.22 | 0.1 | air |  |
| 27 | 186.095 | 3.5 | 1.65844 / 50.9 | element 15 |
| 28 | -63.844 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.1 | mm | 0.144 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.37 | mm | 0.153 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 102 | mm | 0.408 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.37 | mm | 0.153 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 47.8871). The
  patent means something else, or the number was misread.
