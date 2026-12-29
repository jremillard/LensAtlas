# Zoom lens, 15 elements, 36.22 to 101.35 mm, f/4

- lens: US4504124A/embodiment-2
- source: US4504124A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.22 to 101.35
- f_number: 4
- half_field_deg: 31 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 15 elements with
spherical surfaces only. The focal length is 36.22 to 101.35 mm at f/4, with a half field of 31 to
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
| 1 | 36.22 | 4 | 31 | 0.69 | 14.77 | 10.8 | 51.104574 |
| 2 | 60.588 | 4 | not given | 12.16 | 8.45 | 6.3 | 60.823173 |
| 3 | 101.35 | 4 | 12 | 20.85 | 2 | 2.23 | 73.17945 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 203.0261 | 2.5 | 1.80518 / 25.43 | element 1 |
| 2 | 52.9932 | 0.5 | air |  |
| 3 | 52.9035 | 6.8 | 1.58875 / 51.18 | element 2 |
| 4 | -140.4751 | 0.1 | air |  |
| 5 | 37.3707 | 5 | 1.58913 / 60.97 | element 3 |
| 6 | 100.0258 | d6 | air |  |
| 7 | 200.2647 | 1.4 | 1.7725 / 49.66 | element 4 |
| 8 | 18.688 | 2.5 | air |  |
| 9 | 26.9624 | 3.5 | 1.76182 / 26.55 | element 5 |
| 10 | -65.0322 | 1.2 | 1.7859 / 44.18 | element 6 |
| 11 | 31.8034 | 2.5 | air |  |
| 12 | -34.5237 | 1.2 | 1.6968 / 55.52 | element 7 |
| 13 | 16.6973 | 3.5 | 1.834 / 37.16 | element 8 |
| 14 | 83.6591 | d14 | air |  |
| 15 | 34.4923 | 3.5 | 1.51633 / 64.15 | element 9 |
| 16 | -51.951 | 0.11 | air |  |
| 17 | 38.283 | 3 | 1.58913 / 60.97 | element 10 |
| 18 | -80.4479 | 1 | air |  |
| 19 | -37.5878 | 1.2 | 1.7552 / 27.51 | element 11 |
| 20 | 155.4431 | d20 | air |  |
| 21 | 50.0702 | 4.08 | 1.72 / 50.25 | element 12 |
| 22 | -62.1239 | 3.24 | air |  |
| 23 | -31.927 | 1.2 | 1.834 / 37.16 | element 13 |
| 24 | 44.9892 | 2.1 | air |  |
| 25 | -304.0858 | 2.5 | 1.66672 / 48.32 | element 14 |
| 26 | -27.609 | 0.1 | air |  |
| 27 | 131.0817 | 2.7 | 1.6968 / 55.52 | element 15 |
| 28 | -112.5991 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.22 | mm | 0.145 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 60.588 | mm | 0.242 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 101.35 | mm | 0.405 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is just in front of the third lens group, which begins with surface
  15, and moves with it.
- Aperture and field: the text gives F/4 and 24 to 62 degrees for the lenses of this invention
  together.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 105.099). With
  2.50 instead of the printed 2.00 for d14 the focal length would be right, so this is probably a
  misprint.
