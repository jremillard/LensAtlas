# Zoom lens, 14 elements, 14 to 42 mm

- lens: US4701034A/embodiment-8
- source: US4701034A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 14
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
14 elements with spherical surfaces only. The focal length is 14 to 42 mm. The table gives 3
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

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 14 | not given | not given | 0.6 | 14.0324 | 2.3119 | 23.302107 |
| 2 | 24.25 | not given | not given | 8.038 | 5.201 | 3.735 | 23.271857 |
| 3 | 42 | not given | not given | 13.37 | 2.643 | 0.854 | 23.373749 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.1407 | 1.16 | 1.80518 / 25.43 | element 1 |
| 2 | 29.2813 | 7.3 | 1.6228 / 57.06 | element 2 |
| 3 | -142.5699 | 0.17 | air |  |
| 4 | 29.4855 | 5.6 | 1.62012 / 49.66 | element 3 |
| 5 | 188.5203 | d5 | air |  |
| 6 | -2148.9531 | 1.04 | 1.734 / 51.49 | element 4 |
| 7 | 12.7344 | 3.95 | air |  |
| 8 | -19.2458 | 1.04 | 1.6935 / 53.23 | element 5 |
| 9 | 14.4976 | 3.1 | 1.84666 / 23.88 | element 6 |
| 10 | -336.4032 | d10 | air |  |
| 11 | -21.0833 | 1 | 1.6968 / 55.52 | element 7 |
| 12 | -51.2968 | d12 | air |  |
| 13 | 103.8053 | 2.6678 | 1.72916 / 54.68 | element 8 |
| 14 | -34.5149 | 0.6169 | air |  |
| 15 | infinity | 2 | air | stop |
| 16 | 52.1018 | 3.3386 | 1.6968 / 55.52 | element 9 |
| 17 | -58.1766 | 0.15 | air |  |
| 18 | 30.8549 | 3 | 1.6968 / 55.52 | element 10 |
| 19 | 90.7813 | 1.3 | air |  |
| 20 | -24.0593 | 1 | 1.84666 / 23.88 | element 11 |
| 21 | -184.3586 | 5.8297 | air |  |
| 22 | 136.6332 | 1 | 1.80518 / 25.43 | element 12 |
| 23 | 27.4732 | 1.9396 | air |  |
| 24 | 178.2704 | 4.7972 | 1.56873 / 63.16 | element 13 |
| 25 | -19.8353 | 0.1342 | air |  |
| 26 | 27.9084 | 4.6096 | 1.48749 / 70.15 | element 14 |
| 27 | -64.6149 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | lens table of Embodiment 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.95 | mm | 0.007 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 24.25 | mm | 0.097 | printed | lens table of Embodiment 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.95 | mm | 0.0121 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 42 | mm | 0.168 | printed | lens table of Embodiment 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.95 | mm | 0.021 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 23.3021),
  `bf_2` (calculated 23.2719), `bf_3` (calculated 23.3737). The patent means something else, or the
  number was misread.
