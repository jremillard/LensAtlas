# Reproduction lens, 8 elements, 81.08 to 79.93 mm, f/5 to 4.92

- lens: US5247394A/example-2
- source: US5247394A
- example: Example 3, Tables 5 and 6 in text.md
- type: reproduction lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 81.08 to 79.93
- f_number: 5 to 4.92
- half_field_deg: not given
- magnification: -0.214 to -0.143
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Asahi Kogaku Kogyo K.K. from the patent "Reading zoom lens system". It has 8
elements with spherical surfaces only. The focal length is 81.08 to 79.93 mm at f/5 to 4.92. It is
used at a magnification of -0.214 to -0.143. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d10 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 81.08 | 5 | not given | 414.6649 | -0.214 | 8.13 | 54.113369 |
| 2 | 80.5 | 4.96 | not given | 488.1614 | -0.178 | 4.708 | 54.061233 |
| 3 | 79.93 | 4.92 | not given | 594.9742 | -0.143 | 1.276 | 54.098047 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.957 | 4.5 | 1.7432 / 49.3 | element 1 |
| 2 | 540 | 3.64 | air |  |
| 3 | 23.86 | 5.69 | 1.741 / 52.6 | element 2 |
| 4 | 50 | 4.44 | 1.71736 / 29.5 | element 3 |
| 5 | 20.325 | 24.4 | air |  |
| 6 | -14.548 | 2 | 1.6668 / 33.1 | element 4 |
| 7 | -43.733 | 5.26 | 1.7725 / 49.6 | element 5 |
| 8 | -20.16 | 0.1 | air |  |
| 9 | infinity | 3.79 | 1.60717 / 40.3 | element 6 |
| 10 | -65.76 | d10 | air |  |
| 11 | -287.519 | 2.48 | 1.80518 / 25.4 | element 7 |
| 12 | 109.125 | 5.94 | 1.6727 / 32.1 | element 8 |
| 13 | -109.125 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 81.08 | mm | 0.324 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 80.5 | mm | 0.322 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 79.93 | mm | 0.32 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 54.2 | mm | 0.217 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the magnification -0.214, -0.178, -0.143 but no object distance. The object
  distance and the last thickness are calculated from it.
- Table 6 prints d10 in the reverse order, 1.276, 4.708, 8.130. Only with 8.130 at the
  magnification -0.214 do the printed focal lengths follow, and the image stays at the printed
  back focus of 54.20 in all three positions, which includes the cover glass of the sensor. So the
  order is turned here.
- This is Example 3 of the patent. The file is called example-2 because the program counted the
  tables.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 42.3475). The
  patent means something else, or the number was misread.
