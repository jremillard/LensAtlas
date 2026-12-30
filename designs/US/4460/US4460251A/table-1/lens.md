# Zoom lens, 12 elements, 12.5 to 49 mm, f/1.85

- lens: US4460251A/table-1
- source: US4460251A
- example: TABLE 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 12.5 to 49
- f_number: 1.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens focusing system". It
has 12 elements with spherical surfaces only. The focal length is 12.5 to 49 mm at f/1.85. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d12 | d22 |
|---|---|---|---|---|---|---|
| 1 | 12.5 | 1.85 | 0.1 | 23.87 | 5.68 | 13.39752 |
| 2 | 49 | 1.85 | 21.66 | 2.45 | 5.54 | 13.39834 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.999 | 7.29 | 1.54771 / 62.9 | element 1 |
| 2 | -55.249 | 0.84 | 1.80518 / 25.4 | element 2 |
| 3 | -183.803 | 0.07 | air |  |
| 4 | 33.22 | 6.03 | 1.6516 / 58.6 | element 3 |
| 5 | 123.546 | d5 | air |  |
| 6 | 41.695 | 1.17 | 1.883 / 42.1 | element 4 |
| 7 | 11.412 | 6.93 | air |  |
| 8 | -31.362 | 0.76 | 1.48749 / 70.1 | element 5 |
| 9 | 15.191 | 3.48 | 1.80518 / 25.4 | element 6 |
| 10 | 56.996 | d10 | air |  |
| 11 | -17.074 | 1.25 | 1.618 / 63.4 | element 7 |
| 12 | -24.203 | d12 | air |  |
| 13 | 526.735 | 2.12 | 1.7725 / 49.6 | element 8 |
| 14 | -35.906 | 9.21 | air |  |
| 15 | 20.524 | 3.36 | 1.56873 / 63.1 | element 9 |
| 16 | -268.84 | 0.1 | air |  |
| 17 | 13.705 | 3.5 | 1.51821 / 65 | element 10 |
| 18 | 63.658 | 0.89 | air |  |
| 19 | -6730.378 | 4.45 | 1.80518 / 25.4 | element 11 |
| 20 | 10.283 | 5.49 | air |  |
| 21 | 21.604 | 5.67 | 1.67 / 57.4 | element 12 |
| 22 | -90.913 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.5 | mm | 0.05 | printed | TABLE 1 in text.md |
| f_2 | focal length | position 2 | 49 | mm | 0.196 | printed | TABLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives only the two ends of the zoom range.
- The table was read by an AI from the text of the patent and traced before it was taken.
