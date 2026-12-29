# Zoom lens, 9 elements, 29.02 to 53.93 mm, f/3.97 to 5.76

- lens: US5668668A/embodiment-15
- source: US5668668A
- example: Embodiment 15, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.02 to 53.93
- f_number: 3.97 to 5.76
- half_field_deg: 38.16 to 21.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with five lens groups". It has 9
elements with spherical surfaces only. The focal length is 29.02 to 53.93 mm at f/3.97 to 5.76, with
a half field of 38.16 to 21.45 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 |
|---|---|---|---|---|---|---|
| 1 | 29.02 | 3.97 | 38.16 | 23.69493 | 6.76153 | 38.57567 |
| 2 | 35 | 4.88 | 28.005 | 9.80393 | 6.89333 | 47.78906 |
| 3 | 53.93 | 5.76 | 21.455 | 0.99703 | 5.20253 | 58.67398 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.2114 | 1.5 | 1.67025 / 57.5 | element 1 |
| 2 | 17.5647 | 9 | air |  |
| 3 | 219.3762 | 1.5 | 1.76684 / 46.8 | element 2 |
| 4 | 23.9348 | 1.5 | air |  |
| 5 | 23.203 | 3.9 | 1.7495 / 35.2 | element 3 |
| 6 | 85.5901 | d6 | air |  |
| 7 | 35.699 | 3.8 | 1.64 / 60 | element 4 |
| 8 | -57.4167 | 1 | 1.80518 / 25.5 | element 5 |
| 9 | -86.7285 | 1 | air |  |
| 10 | 27.4452 | 1.5 | 1.79504 / 28.6 | element 6 |
| 11 | 19.8264 | 2 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 17.9894 | 3.5 | 1.7495 / 35.2 | element 7 |
| 14 | -51.6005 | 1 | air |  |
| 15 | -28.8329 | 4.8 | 1.79504 / 28.6 | element 8 |
| 16 | 18.9279 | 1.3 | air |  |
| 17 | -69.9586 | 3.6 | 1.56883 / 56.1 | element 9 |
| 18 | -17.4637 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.02 | mm | 0.116 | printed | lens table of Embodiment 15 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Embodiment 15 in text.md |
| f_3 | focal length | position 3 | 53.93 | mm | 0.216 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 40.3093). The
  half field of position 2 belongs to about 40 mm, so the printed 35 mm is probably a misprint.
