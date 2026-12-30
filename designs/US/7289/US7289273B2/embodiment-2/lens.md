# Zoom lens, 5 elements, 3.27459 to 8.46658 mm, f/2.8347 to 4.8166

- lens: US7289273B2/embodiment-2
- source: US7289273B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.27459 to 8.46658
- f_number: 2.8347 to 4.8166
- half_field_deg: 37.8 to 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging apparatus
having the same". It has 5 elements and 7 aspheric surfaces. The focal length is 3.27459 to 8.46658
mm at f/2.8347 to 4.8166, with a half field of 37.8 to 14.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d12 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 3.27459 | 2.8347 | 37.8 | 4.59902 | 0.5783 | 0.58496 | 0.000146 |
| 2 | 5.06808 | 3.5042 | 24.9 | 2.33423 | 2.0221 | 0.57612 | -0.002987 |
| 3 | 8.46658 | 4.8166 | 14.7 | 0.65744 | 4.71846 | 0.58491 | 0.00376 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -45.008 | 0.899 | 1.52542 / 55.78 | element 1, asphere |
| 2 | 3.9568 | d2 | air | asphere |
| 3 | infinity | 0.6693 | air | stop |
| 4 | 2.6162 | 1.3155 | 1.52542 / 55.78 | element 2, asphere |
| 5 | -3.3324 | 0.9734 | air | asphere |
| 6 | -8.5682 | 1.1515 | 1.60687 / 27.03 | element 3 |
| 7 | 3.4544 | d7 | air | asphere |
| 8 | 14.9964 | 0.1 | 1.60687 / 27.03 | element 4 |
| 9 | 7 | 1.2081 | 1.52542 / 55.78 | element 5, asphere |
| 10 | -4.9165 | 0.8 | air | asphere |
| 11 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 12 | infinity | d12 | air |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -1.6114E-02 | 2.4254E-03 | -1.2403E-04 |
| 2 | 0 | -2.212E-02 | 4.9977E-03 | -3.1633E-04 |
| 4 | -3.6667 | 1.488E-02 | -1.9691E-03 | 0 |
| 5 | 0 | 1.1657E-02 | -2.7078E-03 | 1.0504E-03 |
| 7 | 3.2972 | -1.1181E-02 | 2.4364E-03 | -8.9622E-04 |
| 9 | 0 | -6E-03 | 0 | 0 |
| 10 | -1.8635 | 1.6675E-03 | 2.1495E-04 | -3.934E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.27459 | mm | 0.0131 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 5.06808 | mm | 0.0203 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 8.46658 | mm | 0.0339 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
