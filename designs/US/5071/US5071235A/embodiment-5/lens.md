# Zoom lens, 4 elements, 36 to 49 mm, f/5.6 to 7.6

- lens: US5071235A/embodiment-5
- source: US5071235A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36 to 49
- f_number: 5.6 to 7.62
- half_field_deg: 31 to 23.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Small type variable focal length lens". It has 4
elements with spherical surfaces only. The focal length is 36 to 49 mm at f/5.6 to 7.6, with a half
field of 15.5 to 11.9 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.08 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d7 |
|---|---|---|---|---|---|
| 1 | 36 | 5.6 | 31 | 24 | 7.750591 |
| 2 | 49 | 7.62 | 23.8 | 14.88 | 25.61977 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.707 | 2 | 1.7725 / 49.6 | element 1 |
| 2 | 20.597 | 2.16 | air |  |
| 3 | -21.814 | 5.99 | 1.60342 / 38 | element 2 |
| 4 | -5.32 | 2.86 | 1.80518 / 25.4 | element 3 |
| 5 | -10.249 | d5 | air |  |
| 6 | -28.974 | 1 | 1.56883 / 56.3 | element 4 |
| 7 | 125.97 | d7 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 49 | mm | 0.196 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the diaphragm is between the two positive meniscus lenses, whose concave
  sides face each other.
- Field: the patent prints ω, the half field (36 mm x tan 31° is half of the diagonal of 35 mm
  film).
