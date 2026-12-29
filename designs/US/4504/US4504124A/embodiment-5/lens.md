# Zoom lens, 15 elements, 36.22 to 101.35 mm, f/4

- lens: US4504124A/embodiment-5
- source: US4504124A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.22 to 101.35
- f_number: 4
- half_field_deg: 32 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 15 elements with
spherical surfaces only. The focal length is 36.22 to 101.35 mm at f/4, with a half field of 32 to
12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d20 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 36.22 | 4 | 32 | 0.82 | 15.84 | 9.51 | 50.228757 |
| 2 | 60.588 | 4 | not given | 12.36 | 8.91 | 4.9 | 61.657945 |
| 3 | 101.35 | 4 | 12 | 22.45 | 2.93 | 0.8 | 71.692882 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 336.568 | 2.5 | 1.7552 / 27.51 | element 1 |
| 2 | 51.2875 | 1.5 | air |  |
| 3 | 52.8538 | 7.8 | 1.6935 / 53.23 | element 2 |
| 4 | -257.2847 | 0.1 | air |  |
| 5 | 44.5048 | 4.7 | 1.58913 / 60.97 | element 3 |
| 6 | 168.3003 | d6 | air |  |
| 7 | 152.7245 | 1.5 | 1.7725 / 49.66 | element 4 |
| 8 | 19.3909 | 2.9 | air |  |
| 9 | 46.1614 | 3.5 | 1.76182 / 26.55 | element 5 |
| 10 | -34.35 | 1.2 | 1.7859 / 44.18 | element 6 |
| 11 | 75.0166 | 1.6 | air |  |
| 12 | -34.7288 | 1.2 | 1.6935 / 53.23 | element 7 |
| 13 | 16.2332 | 3.5 | 1.834 / 37.16 | element 8 |
| 14 | 72.3062 | d14 | air |  |
| 15 | 32.318 | 4.1 | 1.5725 / 57.76 | element 9 |
| 16 | -52.2151 | 0.11 | air |  |
| 17 | 60.1866 | 2.4 | 1.691 / 54.84 | element 10 |
| 18 | -147.8576 | 1.6 | air |  |
| 19 | -34.8713 | 1.2 | 1.78472 / 25.68 | element 11 |
| 20 | 1241.593 | d20 | air |  |
| 21 | 44.5951 | 3.4 | 1.6968 / 55.52 | element 12 |
| 22 | -59.0046 | 4.44 | air |  |
| 23 | -29.1382 | 1.2 | 1.8061 / 40.95 | element 13 |
| 24 | 42.7114 | 1.8 | air |  |
| 25 | -124.492 | 3.17 | 1.6583 / 57.33 | element 14 |
| 26 | -27.9011 | 0.1 | air |  |
| 27 | 272.8908 | 2.95 | 1.6583 / 57.33 | element 15 |
| 28 | -57.0148 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.22 | mm | 0.145 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 60.588 | mm | 0.242 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 101.35 | mm | 0.405 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Aperture: the text gives F/4 for the lenses of this invention, not for this table alone.
- Field: the text gives full angles of 64 to 24 degrees for the zoom range of the lenses of this
  invention, not for this table alone.
- Stop: the text says that it is just in front of the third lens group. Its distance is not printed.
