# Zoom lens, 17 elements, 36 to 102 mm, f/2.9

- lens: US5412507A/embodiment-3
- source: US5412507A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102
- f_number: 2.9
- half_field_deg: 31.4 to 11.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Great aperture zoom lens". It has 17 elements and
2 aspheric surfaces. The focal length is 36 to 102 mm at f/2.9, with a half field of 31.4 to 11.8
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 2.9 | 31.4 | 2.8132 | 17.0438 | 9.2204 | 37.99783 |
| 2 | 60 | 2.9 | not given | 14.8108 | 9.1976 | 5.0689 | 46.884483 |
| 3 | 102 | 2.9 | 11.8 | 25.7954 | 1.986 | 1.296 | 54.181336 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.113 | 2.5 | 1.84666 / 23.8 | element 1 |
| 2 | 67.826 | 10.5 | 1.64 / 60 | element 2 |
| 3 | -364.797 | 0.1 | air |  |
| 4 | 40.616 | 6 | 1.64 / 60 | element 3 |
| 5 | 75.574 | d5 | air |  |
| 6 | 82.175 | 1.5 | 1.713 / 53.9 | element 4, asphere |
| 7 | 24.525 | 6.75 | air |  |
| 8 | -32.141 | 1.6 | 1.84042 / 43.3 | element 5 |
| 9 | 20.629 | 3 | 1.64831 / 33.7 | element 6 |
| 10 | 45.237 | 0.5 | air |  |
| 11 | 43.655 | 6.3 | 1.80458 / 25.5 | element 7 |
| 12 | -23.037 | 0.3 | air |  |
| 13 | -21.985 | 1.5 | 1.90265 / 35.7 | element 8 |
| 14 | -143.16 | d14 | air |  |
| 15 | 64.067 | 10 | 1.5168 / 64.1 | element 9 |
| 16 | -19.537 | 1.6 | 1.79631 / 40.9 | element 10 |
| 17 | -88.675 | 0.1 | air |  |
| 18 | 51.289 | 7 | 1.5168 / 64.1 | element 11 |
| 19 | -53.235 | 1.6 | 1.80384 / 33.9 | element 12 |
| 20 | -110.016 | d20 | air |  |
| 21 | 160.677 | 11 | 1.713 / 53.9 | element 13 |
| 22 | -24.301 | 1.8 | 1.79631 / 40.9 | element 14 |
| 23 | -49.907 | 0.5 | air |  |
| 24 | 32.995 | 7 | 1.64 / 60 | element 15 |
| 25 | -373.76 | 5.45 | air |  |
| 26 | -49.791 | 1.8 | 1.84042 / 43.3 | element 16 |
| 27 | 34.181 | 6.1 | air |  |
| 28 | 62.042 | 3.6 | 1.62041 / 60.1 | element 17, asphere |
| 29 | -1435.177 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 18.3962 | 3.3398E-06 | -1.9602E-10 | -7.8904E-12 | 1.3752E-13 |
| 28 | -0.86563 | -1.995E-06 | 5.1139E-09 | -3.0096E-11 | 6.8708E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.9988 | mm | 0.152 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.886 | mm | 0.188 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 54.1834 | mm | 0.217 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it immediately in front of the third lens unit. It does not say at what
  distance, so surface 15 next to it is used.
