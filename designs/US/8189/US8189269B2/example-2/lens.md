# Zoom lens, 15 elements, 203 to 485 mm, f/3.92 to 5.79

- lens: US8189269B2/example-2
- source: US8189269B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 203 to 485
- f_number: 3.92 to 5.79
- half_field_deg: 5.95 to 2.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus equipped
therewith and method for manufacturing the zoom optical system". It has 15 elements with spherical
surfaces only. The focal length is 203 to 485 mm at f/3.92 to 5.79, with a half field of 5.95 to 2.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d16 | d21 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 203 | 3.92 | 5.95 | 74.455 | 46.821 | 0.2 | 32.182 | 46.633655 |
| 2 | 305 | 4.88 | 3.97 | 96.231 | 27.971 | 6.672 | 20.741 | 70.475177 |
| 3 | 485 | 5.79 | 2.5 | 131.721 | 14.938 | 13.126 | 0.2 | 97.565765 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 347.4248 | 2.2 | 1.882997 / 40.76 | element 1 |
| 2 | 146.0225 | 11.4567 | 1.49782 / 82.51 | element 2 |
| 3 | -562.8397 | 0.2 | air |  |
| 4 | 143.3073 | 9.434 | 1.49782 / 82.51 | element 3 |
| 5 | -5914.973 | d5 | air |  |
| 6 | -103.3794 | 3.8878 | 1.592701 / 35.3 | element 4 |
| 7 | -64.4995 | 1 | air |  |
| 8 | -84.9358 | 1.5 | 1.882997 / 40.76 | element 5 |
| 9 | 61.7704 | 3.6004 | 1.784723 / 25.68 | element 6 |
| 10 | 2004.3015 | 8.6533 | air |  |
| 11 | -34.6015 | 2.6259 | 1.5168 / 64.11 | element 7 |
| 12 | -39.7969 | d12 | air |  |
| 13 | 169.6277 | 7.0348 | 1.699998 / 48.08 | element 8 |
| 14 | -54.313 | 2 | 1.86074 / 23.06 | element 9 |
| 15 | -86.0482 | 0.2 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 125.8628 | 2.9436 | 1.49782 / 82.51 | element 10 |
| 18 | 962.3746 | 0.2 | air |  |
| 19 | 82.9966 | 5.6727 | 1.48749 / 70.4 | element 11 |
| 20 | -102.7506 | 2 | 1.882997 / 40.76 | element 12 |
| 21 | 1126.4921 | d21 | air |  |
| 22 | 61.9956 | 1.2 | 1.882997 / 40.76 | element 13 |
| 23 | 32.1728 | 19.0123 | air |  |
| 24 | -153.3232 | 1.5 | 1.7859 / 44.17 | element 14 |
| 25 | 27.2143 | 5.4404 | 1.85026 / 32.35 | element 15 |
| 26 | 2940.9598 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 203 | mm | 0.812 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 46.632 | mm | 0.187 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 305 | mm | 1.22 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 70.473 | mm | 0.282 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 485 | mm | 1.94 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 97.562 | mm | 0.39 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
