# Zoom lens, 15 elements, 12.42 to 69.46 mm, f/1.4

- lens: US4572620A/embodiment-2
- source: US4572620A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.42 to 69.46
- f_number: 1.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 15 elements with
spherical surfaces only. The focal length is 12.42 to 69.46 mm at f/1.4. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.05 behind surface 15, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 5.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 12.42 | 1.4 | not given | 1.353 | 28.431 | 2.797 | 2.383251 |
| 2 | 30 | 1.4 | not given | 17.74 | 8.774 | 6.067 | 2.383051 |
| 3 | 69.46 | 1.4 | not given | 27.135 | 4.242 | 1.203 | 2.384338 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 163.4077 | 1.5 | 1.78472 / 25.68 | element 1 |
| 2 | 48.4737 | 1 | air |  |
| 3 | 49.3624 | 9.3 | 1.62041 / 60.27 | element 2 |
| 4 | -111.7425 | 0.1 | air |  |
| 5 | 36.1884 | 6.4 | 1.6968 / 55.52 | element 3 |
| 6 | 82.5047 | d6 | air |  |
| 7 | 97.862 | 1 | 1.6968 / 55.52 | element 4 |
| 8 | 15.26 | 4.5 | air |  |
| 9 | -21.833 | 1 | 1.7725 / 49.66 | element 5 |
| 10 | 20.759 | 4.5 | 1.84666 / 23.88 | element 6 |
| 11 | -299.975 | d11 | air |  |
| 12 | -31.021 | 1.5 | 1.62041 / 60.27 | element 7 |
| 13 | infinity | d13 | air |  |
| 14 | -217.555 | 3 | 1.49216 / 57.5 | element 8 |
| 15 | -29.1151 | 0.1 | air |  |
| 16 | 114.5486 | 4 | 1.497 / 81.61 | element 9 |
| 17 | -42.1253 | 4 | air |  |
| 18 | 19.1046 | 6.2 | 1.6968 / 56.49 | element 10 |
| 19 | 327.6174 | 0.1 | air |  |
| 20 | 16.045 | 4 | 1.49216 / 57.5 | element 11 |
| 21 | 32.1306 | 1.47 | air |  |
| 22 | -218.0205 | 2.09 | 1.80518 / 25.43 | element 12 |
| 23 | 13.4794 | 6.58 | air |  |
| 24 | 17.3486 | 4.08 | 1.80518 / 25.43 | element 13 |
| 25 | 10.733 | 4.97 | air |  |
| 26 | 15.5448 | 4 | 1.62041 / 60.27 | element 14 |
| 27 | 70.52 | 2.34 | air |  |
| 28 | 15.5188 | 3.7 | 1.62041 / 60.27 | element 15 |
| 29 | 283.9027 | 0.26 | air |  |
| 30 | infinity | 3.1 | 1.51633 / 64.15 |  |
| 31 | infinity | 0.05 | air |  |
| 32 | infinity | 3.4 | 1.45875 / 67.8 |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.42 | mm | 0.0497 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 69.46 | mm | 0.278 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Aperture and image height: the text gives F/1.4 and 5.5 for the lenses of this invention together.
