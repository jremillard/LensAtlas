# Zoom lens, 9 elements, 36 to 68 mm, f/3.5 to 5.55

- lens: US5715097A/embodiment-4
- source: US5715097A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 3.5 to 5.55
- half_field_deg: 32.52 to 17.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 9 elements with spherical
surfaces only. The focal length is 36 to 68 mm at f/3.5 to 5.55, with a half field of 32.52 to 17.64
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d18 |
|---|---|---|---|---|---|
| 1 | 36 | 3.5 | 32.515 | 24.11482 | 43.862507 |
| 2 | 50 | 4.37 | 23.71 | 10.36082 | 55.562703 |
| 3 | 68 | 5.55 | 17.64 | 0.99892 | 70.605759 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.606 | 1.5 | 1.6968 / 55.6 | element 1 |
| 2 | 16.3986 | 8.3 | air |  |
| 3 | -44.2941 | 1.1 | 1.74442 / 49.5 | element 2 |
| 4 | 83.7864 | 0.5 | air |  |
| 5 | 34.7491 | 4.6 | 1.62588 / 35.7 | element 3 |
| 6 | -76.8711 | d6 | air |  |
| 7 | 20.7417 | 4 | 1.58913 / 61.1 | element 4 |
| 8 | -80 | 1 | 1.69895 / 30 | element 5 |
| 9 | 146.6641 | 1 | air |  |
| 10 | 16.3777 | 1 | 1.7495 / 35.2 | element 6 |
| 11 | 13.1694 | 10.50522 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 19.8116 | 4 | 1.67162 / 38.8 | element 7 |
| 14 | -188.9723 | 1 | air |  |
| 15 | -58.2579 | 6 | 1.71736 / 29.5 | element 8 |
| 16 | 17.9096 | 1 | air |  |
| 17 | 34.2637 | 4.5 | 1.60717 / 40.3 | element 9 |
| 18 | -84.7448 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.86206 | mm | 0.175 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 55.56206 | mm | 0.222 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 70.60484 | mm | 0.282 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
