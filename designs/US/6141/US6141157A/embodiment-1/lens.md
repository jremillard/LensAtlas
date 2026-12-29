# Zoom lens, 22 elements, 8.5 to 127.5 mm, f/1.7

- lens: US6141157A/embodiment-1
- source: US6141157A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 8.5 to 127.5
- f_number: 1.7
- half_field_deg: 32.9 to 51.42
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 22 elements with spherical
surfaces only. The focal length is 8.5 to 127.5 mm at f/1.7, with a half field of 32.9 to 51.42
degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d19 | d22 | d43 |
|---|---|---|---|---|---|---|---|
| 1 | 8.5 | 1.7 | 32.9 | 0.56 | 43.36 | 6.06 | 7.819978 |
| 2 | 17 | 1.7 | not given | 19.32 | 21.84 | 8.83 | 7.814039 |
| 3 | 34 | 1.7 | not given | 31.98 | 7.76 | 10.25 | 7.81708 |
| 4 | 102.85 | 1.7 | not given | 43.76 | 2.75 | 3.48 | 7.820572 |
| 5 | 127.5 | 1.7 | 51.425 | 45.04 | 4.62 | 0.33 | 7.820257 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -246.104 | 2.48 | 1.81265 / 25.4 | element 1 |
| 2 | 146.21 | 4.05 | air |  |
| 3 | 228.984 | 9.98 | 1.49845 / 81.6 | element 2 |
| 4 | -120.931 | 0.02 | 1.49375 / 57.4 | element 3 |
| 5 | -204.283 | 7.28 | air |  |
| 6 | 151.904 | 7.88 | 1.43496 / 95.1 | element 4 |
| 7 | -233.073 | 0.15 | air |  |
| 8 | 102.1 | 7.44 | 1.6052 / 65.5 | element 5 |
| 9 | -1025.703 | 0.15 | air |  |
| 10 | 55.225 | 5.35 | 1.77621 / 49.6 | element 6 |
| 11 | 96.385 | d11 | air |  |
| 12 | 41.75 | 0.89 | 1.88814 / 40.8 | element 7 |
| 13 | 15.602 | 5.58 | air |  |
| 14 | -45.024 | 0.79 | 1.82017 / 46.6 | element 8 |
| 15 | 29.861 | 4.07 | air |  |
| 16 | 31.483 | 4.45 | 1.85501 / 23.9 | element 9 |
| 17 | -47.397 | 0.67 | air |  |
| 18 | -31.095 | 0.79 | 1.77621 / 49.6 | element 10 |
| 19 | 163.033 | d19 | air |  |
| 20 | -26.422 | 0.89 | 1.77621 / 49.6 | element 11 |
| 21 | 46.908 | 2.58 | 1.85501 / 23.9 | element 12 |
| 22 | -289.101 | d22 | air |  |
| 23 | infinity | 1.09 | air | stop |
| 24 | 176.473 | 3.88 | 1.51977 / 52.4 | element 13 |
| 25 | -41.794 | 0.2 | air |  |
| 26 | 111.875 | 2.7 | 1.51977 / 52.4 | element 14 |
| 27 | -178.082 | 0.2 | air |  |
| 28 | 68.69 | 6 | 1.51977 / 52.4 | element 15 |
| 29 | -31.445 | 1.29 | 1.82017 / 46.6 | element 16 |
| 30 | -205.464 | 31.78 | air |  |
| 31 | 64.608 | 5.65 | 1.48915 / 70.2 | element 17 |
| 32 | -41.119 | 0.2 | air |  |
| 33 | -82.277 | 1.39 | 1.83932 / 37.2 | element 18 |
| 34 | 30.253 | 5.74 | 1.50349 / 56.4 | element 19 |
| 35 | -298.031 | 0.2 | air |  |
| 36 | 62.631 | 6.75 | 1.48915 / 70.2 | element 20 |
| 37 | -25.714 | 1.39 | 1.83932 / 37.2 | element 21 |
| 38 | -57.377 | 0.2 | air |  |
| 39 | 36.302 | 4.5 | 1.51314 / 60.5 | element 22 |
| 40 | -603.859 | 3.97 | air |  |
| 41 | infinity | 30 | 1.60718 / 38 |  |
| 42 | infinity | 16.2 | 1.51825 / 64.2 |  |
| 43 | infinity | d43 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.5 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 17 | mm | 0.068 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | lens table of Embodiment 1 in text.md |
| f_4 | focal length | position 4 | 102.85 | mm | 0.411 | printed | lens table of Embodiment 1 in text.md |
| f_5 | focal length | position 5 | 127.5 | mm | 0.51 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent does not say that the indices are at the e line, it names the d line. But its glasses,
  for example 1.49845 / 81.6, have the catalog values of the e line with the Abbe number of the d
  line.
