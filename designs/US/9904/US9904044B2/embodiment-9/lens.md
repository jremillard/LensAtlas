# Zoom lens, 14 elements, 16 to 48 mm, f/3.75 to 4

- lens: US9904044B2/embodiment-9
- source: US9904044B2
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16 to 48
- f_number: 3.75 to 4
- half_field_deg: 42.77 to 17.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 2 aspheric surfaces. The focal length is 16 to 48 mm at
f/3.75 to 4, with a half field of 42.77 to 17.14 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d9 | d11 | d17 | d19 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 16 | 3.75 | 42.77 | 36.52 | 1.45 | 3.34 | 4.04 | 0.93 | 0.41 | 48.834238 |
| 2 | 30 | 3.82 | 26.26 | 8.57 | 10.25 | 22.49 | 2.99 | 1.07 | 1.31 | 48.864809 |
| 3 | 48 | 4 | 17.14 | 1.79 | 1.74 | 37.78 | 0.54 | 0.82 | 4.02 | 48.827085 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.746 | 2.7 | 1.48749 / 70.23 | element 1, asphere |
| 2 | 21.653 | 27.58 | air |  |
| 3 | -61.487 | 1.5 | 1.719995 / 50.23 | element 2 |
| 4 | 82.175 | 2.3 | air |  |
| 5 | 76.776 | 5.8 | 1.651597 / 58.55 | element 3 |
| 6 | -886.071 | d6 | air |  |
| 7 | 152.802 | 7.08 | 1.613397 / 44.3 | element 4 |
| 8 | -30.721 | 1.35 | 1.805181 / 25.42 | element 5 |
| 9 | -69.806 | d9 | air |  |
| 10 | 51.136 | 6.23 | 1.496999 / 81.54 | element 6, asphere |
| 11 | -49.958 | d11 | air |  |
| 12 | infinity | 1.7 | air | stop |
| 13 | -45.913 | 0.8 | 1.834807 / 42.73 | element 7 |
| 14 | 14.211 | 4.64 | 1.84666 / 23.78 | element 8 |
| 15 | 532.716 | 4.79 | air |  |
| 16 | -17.516 | 1.2 | 1.517417 / 52.43 | element 9 |
| 17 | 5082.028 | d17 | air |  |
| 18 | 261.67 | 2.95 | 1.59522 / 67.74 | element 10 |
| 19 | -23.638 | d19 | air |  |
| 20 | -110.686 | 3.77 | 1.59522 / 67.74 | element 11 |
| 21 | -16.345 | 0.9 | 2.0033 / 28.27 | element 12 |
| 22 | -21.793 | d22 | air |  |
| 23 | 126.887 | 4.76 | 1.59522 / 67.74 | element 13 |
| 24 | -19.855 | 0.9 | 1.95375 / 32.32 | element 14 |
| 25 | -77.053 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 2.99107 | 6.86067E-06 | -4.69819E-09 | 8.70648E-12 | -8.07592E-15 | 3.85102E-18 |
| 10 | 0 | -4.23189E-06 | 5.49762E-09 | -5.93754E-11 | 2.58567E-13 | -4.29357E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16 | mm | 0.064 | printed | lens table of Embodiment 9 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 48.84 | mm | 0.195 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | lens table of Embodiment 9 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.84 | mm | 0.195 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 48 | mm | 0.192 | printed | lens table of Embodiment 9 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 48.84 | mm | 0.195 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
