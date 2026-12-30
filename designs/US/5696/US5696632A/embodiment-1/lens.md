# Zoom lens, 11 elements, 38.795 to 82.772 mm

- lens: US5696632A/embodiment-1
- source: US5696632A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 38.795 to 82.772
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens capable of focusing at close range". It
has 11 elements with spherical surfaces only. The focal length is 38.795 to 82.772 mm. The table
gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.795 | not given | not given | 2.1349 | 4.2006 | 2.7064 | 14.739 | 9.566181 |
| 2 | 48.668 | not given | not given | 6.3366 | 3.8697 | 3.0373 | 11.652 | 15.692867 |
| 3 | 59.352 | not given | not given | 9.6078 | 3.5387 | 3.3683 | 9.2666 | 22.039066 |
| 4 | 82.772 | not given | not given | 14.2714 | 2.8767 | 4.0303 | 5.8978 | 35.080186 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.387 | 4.27 | 1.5186 / 69.98 | element 1 |
| 2 | -40.1459 | 1.26 | 1.867074 / 23.01 | element 2 |
| 3 | -65.682 | d3 | air |  |
| 4 | -36.446 | 1.13 | 1.77279 / 49.45 | element 3 |
| 5 | 23.035 | 0.88 | air |  |
| 6 | 18.0899 | 2.89 | 1.72825 / 28.34 | element 4 |
| 7 | -81.9223 | 0.75 | air |  |
| 8 | -20.3912 | 1.13 | 1.77279 / 49.45 | element 5 |
| 9 | -843.303 | d9 | air |  |
| 10 | 166.8174 | 2.13 | 1.5168 / 64.1 | element 6 |
| 11 | -20.9749 | d11 | air |  |
| 12 | infinity | 2.26 | air | stop |
| 13 | 27.6028 | 3.77 | 1.56384 / 60.69 | element 7 |
| 14 | -11.9399 | 1.13 | 1.80458 / 25.5 | element 8 |
| 15 | -28.6707 | d15 | air |  |
| 16 | -56.5292 | 3.39 | 1.80458 / 25.5 | element 9 |
| 17 | -17.7056 | 0.63 | air |  |
| 18 | -22.6944 | 1.26 | 1.79668 / 45.37 | element 10 |
| 19 | -63.674 | 3.77 | air |  |
| 20 | -13.283 | 1.38 | 1.77279 / 49.45 | element 11 |
| 21 | -117.2884 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.795 | mm | 0.155 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.4931 | mm | 0.038 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 48.668 | mm | 0.195 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.5785 | mm | 0.0623 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 59.352 | mm | 0.237 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 21.8669 | mm | 0.0875 | printed | lens table of Embodiment 1 in text.md |
| f_4 | focal length | position 4 | 82.772 | mm | 0.331 | printed | lens table of Embodiment 1 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 34.913 | mm | 0.14 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 9.56618),
  `bf_2` (calculated 15.6929), `bf_3` (calculated 22.0391), `bf_4` (calculated 35.0802). The patent
  means something else, or the number was misread.
