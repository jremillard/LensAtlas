# Zoom lens, 11 elements, 30.901 to 68.003 mm

- lens: US5082360A/embodiment-5
- source: US5082360A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.901 to 68.003
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compound zoom lens". It has 11 elements with
spherical surfaces only. The focal length is 30.901 to 68.003 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.005 behind surface 12, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d14 | d20 |
|---|---|---|---|---|---|
| 1 | 30.9006 | not given | not given | 10.1919 | 9.509752 |
| 2 | 51.8216 | not given | not given | 5.2534 | 30.54856 |
| 3 | 68.0034 | not given | not given | 3.5177 | 46.81845 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.763 | 1.5 | 1.79668 / 45.4 | element 1 |
| 2 | 12.223 | 2.8 | air |  |
| 3 | 17.804 | 4.8 | 1.65128 / 38.2 | element 2 |
| 4 | -117.96 | 2.5 | air |  |
| 5 | -20.603 | 4.2 | 1.79631 / 40.9 | element 3 |
| 6 | -26.173 | 1.3 | air |  |
| 7 | 52.645 | 1 | 1.79631 / 40.9 | element 4 |
| 8 | 9.276 | 5.2 | 1.58267 / 46.5 | element 5 |
| 9 | -69.394 | 1.2 | air |  |
| 10 | 51.684 | 4.6 | 1.48749 / 70.4 | element 6 |
| 11 | -10.366 | 2 | 1.80518 / 25.4 | element 7 |
| 12 | -13.798 | 2.01 | air |  |
| 13 | -35.887 | 1.2 | 1.5186 / 70 | element 8 |
| 14 | -25.338 | d14 | air |  |
| 15 | -40.025 | 2.5 | 1.79631 / 40.9 | element 9 |
| 16 | -15.07 | 1.8 | air |  |
| 17 | -12.815 | 1.1 | 1.713 / 53.9 | element 10 |
| 18 | -138.923 | 3.2 | air |  |
| 19 | -13.816 | 2.1 | 1.713 / 54 | element 11 |
| 20 | -49.714 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.9006 | mm | 0.124 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 51.8216 | mm | 0.207 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 68.0034 | mm | 0.272 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.5124 | mm | 0.038 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.5578 | mm | 0.122 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 46.8357 | mm | 0.187 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies between the seventh and the eighth lens.
