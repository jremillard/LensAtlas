# Camera lens, 12 elements, 38.804 to 153.202 mm, f/4.3 to 11.01

- lens: US5880892A/embodiment-3
- source: US5880892A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 38.804 to 153.202
- f_number: 4.3 to 11.01
- half_field_deg: 29.14 to 7.84
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Variable focal length lens system". It has 12
elements with spherical surfaces only. The focal length is 38.804 to 153.202 mm at f/4.3 to 11.01,
with a half field of 29.14 to 7.84 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d15 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 38.8039 | 4.3 | 29.145 | 1.6326 | 4.3754 | 2.5316 | 18.6826 | 2.5116 | 5.020646 |
| 2 | 75.3465 | 6.88 | 15.505 | 11.9215 | 2.8045 | 4.1025 | 9.6691 | 12.669 | 16.450716 |
| 3 | 113.0189 | 8.99 | 8.98 | 19.1983 | 2.3398 | 4.5672 | 4.9215 | 20.5388 | 26.847411 |
| 4 | 153.2019 | 11.01 | 7.845 | 26.2823 | 1.8837 | 5.0233 | 1.8837 | 28.2532 | 28.626408 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.4129 | 4.2698 | 1.48749 / 70.45 | element 1 |
| 2 | -37.9306 | 1.3814 | 1.84666 / 23.83 | element 2 |
| 3 | -63.2599 | d3 | air |  |
| 4 | -30.9582 | 1.0047 | 1.835 / 42.97 | element 3 |
| 5 | 20.5865 | 1.0047 | air |  |
| 6 | 18.8731 | 2.6372 | 1.78472 / 25.7 | element 4 |
| 7 | -47.1212 | 0.5023 | air |  |
| 8 | -20.6854 | 1.0047 | 1.835 / 42.97 | element 5 |
| 9 | -135.8101 | d9 | air |  |
| 10 | 323.8179 | 2.0093 | 1.48749 / 70.45 | element 6 |
| 11 | -19.4306 | d11 | air |  |
| 12 | infinity | 2.2605 | air | stop |
| 13 | 27.6565 | 4.3953 | 1.48749 / 70.45 | element 7 |
| 14 | -12.2958 | 1.2558 | 1.84666 / 23.83 | element 8 |
| 15 | -22.8266 | d15 | air |  |
| 16 | -49.9703 | 3.014 | 1.84666 / 23.83 | element 9 |
| 17 | -20.6312 | 1.2583 | air |  |
| 18 | -26.6528 | 1.2583 | 1.788 / 47.5 | element 10 |
| 19 | -65.6297 | 3.9296 | air |  |
| 20 | -14.9671 | 1.507 | 1.788 / 47.5 | element 11 |
| 21 | -64.1269 | d21 | air |  |
| 22 | -51.9711 | 1.0047 | 1.62041 / 60.35 | element 12 |
| 23 | -157.248 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.8039 | mm | 0.155 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.0227 | mm | 0.0201 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 75.3465 | mm | 0.301 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.4559 | mm | 0.0658 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 113.0189 | mm | 0.452 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 26.8561 | mm | 0.107 | printed | lens table of Embodiment 3 in text.md |
| f_4 | focal length | position 4 | 153.2019 | mm | 0.613 | printed | lens table of Embodiment 3 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 36.2226 | mm | 0.145 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Printed in the patent, not corrected: with d3 = 23.886 instead of 26.2823 at position 4, the focal
  length and the back focus are the printed ones. The table of the first embodiment has the same
  number.
- **Doubtful values:** a ray tracer gives other values than these: `f_4` (calculated 142.86), `bf_4`
  (calculated 28.6264). The patent means something else, or the number was misread.
