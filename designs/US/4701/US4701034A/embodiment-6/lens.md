# Zoom lens, 13 elements, 14 to 42 mm

- lens: US4701034A/embodiment-6
- source: US4701034A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14 to 42
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Large aperture zoom lens system". It has
13 elements with spherical surfaces only. The focal length is 14 to 42 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 14 | not given | not given | 0.6 | 14.1628 | 2.769 | 23.311071 |
| 2 | 24.25 | not given | not given | 8.158 | 4.601 | 4.81 | 23.273262 |
| 3 | 42 | not given | not given | 13.563 | 3.099 | 0.854 | 23.327226 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.7446 | 1.16 | 1.80518 / 25.43 | element 1 |
| 2 | 29.0371 | 7.3 | 1.6228 / 57.06 | element 2 |
| 3 | -142.5789 | 0.17 | air |  |
| 4 | 29.7376 | 5.6 | 1.62012 / 49.66 | element 3 |
| 5 | 187.5263 | d5 | air |  |
| 6 | 761.2471 | 1.04 | 1.734 / 51.49 | element 4 |
| 7 | 12.6032 | 3.95 | air |  |
| 8 | -19.9311 | 1.04 | 1.6935 / 53.23 | element 5 |
| 9 | 14.431 | 3.1 | 1.84666 / 23.88 | element 6 |
| 10 | -537.6964 | d10 | air |  |
| 11 | -23.9031 | 1 | 1.6968 / 55.52 | element 7 |
| 12 | -49.2275 | d12 | air |  |
| 13 | 83.5278 | 2.6697 | 1.734 / 51.49 | element 8 |
| 14 | -26.0629 | 0.6362 | air |  |
| 15 | infinity | 2 | air | stop |
| 16 | 22.691 | 3.105 | 1.6968 / 52.52 | element 9 |
| 17 | 205.0173 | 1.299 | air |  |
| 18 | -23.8698 | 1 | 1.84666 / 23.88 | element 10 |
| 19 | -199.2548 | 8.6005 | air |  |
| 20 | 152.2247 | 1 | 1.80518 / 25.43 | element 11 |
| 21 | 26.2448 | 1.9319 | air |  |
| 22 | 120.3715 | 4.7975 | 1.56873 / 63.16 | element 12 |
| 23 | -19.9767 | 0.1342 | air |  |
| 24 | 23.9392 | 4.6311 | 1.48749 / 70.15 | element 13 |
| 25 | -72.0532 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.95 | mm | 0.007 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 24.25 | mm | 0.097 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.95 | mm | 0.0121 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 42 | mm | 0.168 | printed | lens table of Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.95 | mm | 0.021 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 23.3111),
  `bf_2` (calculated 23.2733), `bf_3` (calculated 23.3272). The patent means something else, or the
  number was misread.
