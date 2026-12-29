# Zoom lens, 12 elements, 36.299 to 77.89 mm, f/3.69 to 6.09

- lens: US5530593A/embodiment-5
- source: US5530593A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.299 to 77.89
- f_number: 3.69 to 6.09
- half_field_deg: 30.41 to 14.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 12 elements with spherical
surfaces only. The focal length is 36.299 to 77.89 mm at f/3.69 to 6.09, with a half field of 30.41
to 14.97 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d17 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 36.2987 | 3.69 | 30.41 | 3.3902 | 1.6192 | 14.6856 | 6.198847 |
| 2 | 53.7011 | not given | not given | 7.6939 | 3.0534 | 9.1012 | 18.074943 |
| 3 | 77.89 | 6.09 | 14.97 | 13.7691 | 5.0785 | 4.4111 | 30.292256 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -140.041 | 1.5 | 1.80384 / 33.9 | element 1 |
| 2 | 28.595 | 1 | air |  |
| 3 | 29.422 | 5.3 | 1.62041 / 60.1 | element 2 |
| 4 | -43.637 | 0.1 | air |  |
| 5 | 23.362 | 2.6 | 1.62041 / 60.1 | element 3 |
| 6 | 43.413 | d6 | air |  |
| 7 | -22.611 | 1.1 | 1.80411 / 46.5 | element 4 |
| 8 | 14.355 | 3.1 | 1.74077 / 27.6 | element 5 |
| 9 | -57.808 | 0.8 | air |  |
| 10 | -160.21 | 2 | 1.5186 / 69.9 | element 6 |
| 11 | -19.004 | d11 | air |  |
| 12 | infinity | 2 | air | stop |
| 13 | -14.37 | 5.7 | 1.5186 / 69.9 | element 7 |
| 14 | -9.069 | 1.4 | 1.86074 / 23 | element 8 |
| 15 | -13.774 | 0.1 | air |  |
| 16 | 70.726 | 2.7 | 1.5186 / 69.9 | element 9 |
| 17 | -26.349 | d17 | air |  |
| 18 | -31.599 | 3.4 | 1.79504 / 28.6 | element 10 |
| 19 | -18.398 | 2.2 | air |  |
| 20 | -17.49 | 1.3 | 1.84042 / 43.3 | element 11 |
| 21 | -90.003 | 4 | air |  |
| 22 | -19.905 | 1.4 | 1.713 / 53.9 | element 12 |
| 23 | -54.4 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2987 | mm | 0.145 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 53.7011 | mm | 0.215 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 77.89 | mm | 0.312 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
