# Zoom lens, 13 elements, 100 to 299.699 mm, f/4.5

- lens: US5272564A/embodiment-6
- source: US5272564A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 299.699
- f_number: 4.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens of internal focusing system". It has 13
elements with spherical surfaces only. The focal length is 100 to 299.699 mm at f/4.5. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 4.5 | not given | 2.582 | 38.097 | 19.984 | 59.832765 |
| 2 | 199.697 | 4.5 | not given | 40.076 | 19.307 | 1.28 | 59.833246 |
| 3 | 299.699 | 4.5 | not given | 52.574 | 0.516 | 7.573 | 59.831289 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.5 | 8.5 | 1.48749 / 70.2 | element 1 |
| 2 | -7719.42 | 14.321 | air |  |
| 3 | 78 | 3 | 1.80384 / 33.9 | element 2 |
| 4 | 52.3 | 12.3 | 1.48749 / 70.2 | element 3 |
| 5 | 731.524 | 2.003 | air |  |
| 6 | 6200 | 3 | 1.7495 / 35.2 | element 4 |
| 7 | 279.087 | d7 | air |  |
| 8 | -740 | 2.4 | 1.65844 / 50.8 | element 5 |
| 9 | 43.7 | 11.6 | air |  |
| 10 | -53 | 2.4 | 1.6968 / 55.6 | element 6 |
| 11 | 51.5 | 3.4 | 1.80518 / 25.4 | element 7 |
| 12 | -441.353 | d12 | air |  |
| 13 | 134 | 5.8 | 1.5186 / 70.1 | element 8 |
| 14 | -34.222 | 2.5 | 1.80384 / 33.9 | element 9 |
| 15 | -58.775 | d15 | air |  |
| 16 | 47.4 | 4.8 | 1.48749 / 70.2 | element 10 |
| 17 | -147 | 5.8 | air |  |
| 18 | -144.987 | 3 | 1.7552 / 27.6 | element 11 |
| 19 | 1615.775 | 42.5 | air |  |
| 20 | 119.438 | 4 | 1.62004 / 36.3 | element 12 |
| 21 | -432.036 | 4.2 | air |  |
| 22 | -34.75 | 3 | 1.6968 / 55.6 | element 13 |
| 23 | -75.912 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 199.697 | mm | 0.799 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 299.699 | mm | 1.2 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the aperture diaphragm is fixed in front of the fourth lens group, which
  begins with surface 16. Its distance is not printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
