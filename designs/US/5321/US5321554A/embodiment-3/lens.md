# Wide-angle lens, 12 elements, 100 mm, f/3.5

- lens: US5321554A/embodiment-3
- source: US5321554A
- example: Embodiment 3, in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon Corporation from the patent "Inverse telescopic wide angle lens". It has
12 elements and one aspheric surface. The focal length is 100 mm at f/3.5, with a half field of 50
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 16.447 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1333.575 | 9.868 | 1.7481 / 52.3 | element 1 |
| 2 | 106.71 | 98.305 | air | asphere |
| 3 | 221.38 | 23.026 | 1.713 / 53.93 | element 2 |
| 4 | 138.762 | 106.382 | 1.59507 / 35.51 | element 3 |
| 5 | 923.259 | 1.315 | air |  |
| 6 | 192.744 | 9.868 | 1.6516 / 58.5 | element 4 |
| 7 | 109.801 | 32.894 | air |  |
| 8 | 187.842 | 16.447 | 1.7481 / 52.3 | element 5 |
| 9 | 88.457 | 132.099 | 1.62004 / 36.27 | element 6 |
| 10 | 356.513 | 1.315 | air |  |
| 11 | 139.6 | 13.157 | 1.5168 / 64.1 | element 7 |
| 12 | 348.181 | 24.342 | air |  |
| 13 | 178.124 | 19.736 | 1.5168 / 64.1 | element 8 |
| 14 | -108.565 | 6.578 | 1.79668 / 45.37 | element 9 |
| 15 | 311.912 | 11.184 | air |  |
| 16 | -2911.027 | 4.605 | 1.80384 / 33.92 | element 10 |
| 17 | 158.548 | 34.21 | 1.5168 / 64.1 | element 11 |
| 18 | -112.805 | 1.315 | air |  |
| 19 | 342.313 | 29.605 | 1.5168 / 64.1 | element 12 |
| 20 | -239.277 | 258.613 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -1 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The aspheric table was missing here and was added from the text of the patent: the patent names
  surface 2 a parabola (its kappa = 0 is 1 + K).
