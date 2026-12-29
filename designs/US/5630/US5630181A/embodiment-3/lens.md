# Zoom lens, 11 elements, 39.008 to 153.979 mm, f/4.54 to 10.99

- lens: US5630181A/embodiment-3
- source: US5630181A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.008 to 153.979
- f_number: 4.54 to 10.99
- half_field_deg: 29.21 to 7.82
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 11
elements with spherical surfaces only. The focal length is 39.008 to 153.979 mm at f/4.54 to 10.99,
with a half field of 29.21 to 7.82 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 39.0084 | 4.54 | 29.21 | 2.1456 | 4.2449 | 2.6968 | 17.4965 | 7.929062 |
| 2 | 75.6782 | 7.04 | 15.45 | 12.7395 | 2.3726 | 4.5692 | 9.7233 | 27.87021 |
| 3 | 153.9789 | 10.99 | 7.82 | 24.2747 | 1.8932 | 5.0485 | 2.0194 | 65.54011 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.8824 | 4.291 | 1.48749 / 70.45 | element 1 |
| 2 | -41.6032 | 1.388 | 1.84666 / 23.83 | element 2 |
| 3 | -69.794 | d3 | air |  |
| 4 | -32.6638 | 1.01 | 1.835 / 42.97 | element 3 |
| 5 | 19.4609 | 1.01 | air |  |
| 6 | 18.844 | 2.651 | 1.80518 / 25.46 | element 4 |
| 7 | -56.2625 | 0.505 | air |  |
| 8 | -22.0164 | 1.01 | 1.835 / 43.97 | element 5 |
| 9 | -141.5164 | d9 | air |  |
| 10 | -2309.8481 | 2.019 | 1.48749 / 70.45 | element 6 |
| 11 | -20.0017 | d11 | air |  |
| 12 | infinity | 2.272 | air | stop |
| 13 | 29.1795 | 4.418 | 1.48749 / 70.45 | element 7 |
| 14 | -11.3672 | 1.262 | 1.84666 / 23.83 | element 8 |
| 15 | -19.6237 | d15 | air |  |
| 16 | -48.891 | 3.408 | 1.84666 / 23.83 | element 9 |
| 17 | -19.7867 | 1.704 | air |  |
| 18 | -22.423 | 1.262 | 1.835 / 43.97 | element 10 |
| 19 | -81.3421 | 4.039 | air |  |
| 20 | -14.8022 | 1.515 | 1.7725 / 49.61 | element 11 |
| 21 | -65.9694 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.0084 | mm | 0.156 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 75.6782 | mm | 0.303 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 153.9789 | mm | 0.616 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.9519 | mm | 0.0318 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.5392 | mm | 0.11 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.8801 | mm | 0.264 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 27.8702),
  `bf_3` (calculated 65.5401). The patent prints spaces for this position that do not give them.
