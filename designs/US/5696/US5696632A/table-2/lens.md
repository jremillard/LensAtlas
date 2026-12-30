# Zoom lens, 13 elements, 38.8046 to 146.9311 mm, f/4.1 to 9.7

- lens: US5696632A/table-2
- source: US5696632A
- example: Table 2 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 38.8046 to 146.9311
- f_number: 4.1 to 9.7
- half_field_deg: 29.12 to 8.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens capable of focusing at close range". It
has 13 elements with spherical surfaces only. The focal length is 38.8046 to 146.9311 mm at f/4.1 to
9.7, with a half field of 29.12 to 8.15 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.8046 | 4.1 | 29.12 | 2.1349 | 4.3337 | 2.5733 | 13.6224 | 9.4187 |
| 2 | 69.0699 | 5.8 | 16.68 | 14.5062 | 3.2564 | 3.5606 | 7.0617 | 25.4782 |
| 3 | 100.4655 | 7.5 | 11.67 | 19.979 | 2.3833 | 4.5237 | 3.737 | 41.0549 |
| 4 | 146.9311 | 9.7 | 8.15 | 24.5778 | 1.2553 | 5.6517 | 1.0735 | 62.0188 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.1212 | 4.27 | 1.5186 / 69.98 | element 1 |
| 2 | -46.8523 | 1.26 | 1.86074 / 23.01 | element 2 |
| 3 | -76.4097 | d3 | air |  |
| 4 | -37.029 | 1.13 | 1.79668 / 45.37 | element 3 |
| 5 | 24.7002 | 0.88 | air |  |
| 6 | 19.33 | 2.89 | 1.78472 / 25.8 | element 4 |
| 7 | -122.816 | 0.93 | air |  |
| 8 | -22.3702 | 1.13 | 1.79668 / 45.37 | element 5 |
| 9 | 5400.0365 | d9 | air |  |
| 10 | -1110.1994 | 1.88 | 1.5186 / 69.98 | element 6 |
| 11 | -21.4093 | d11 | air |  |
| 12 | infinity | 2.51 | air | stop |
| 13 | 35.9674 | 1.88 | 1.51823 / 58.9 | element 7 |
| 14 | 125.5814 | 0.13 | air |  |
| 15 | 29.3767 | 3.77 | 1.5186 / 69.98 | element 8 |
| 16 | -13.8166 | 1.26 | 1.80518 / 25.35 | element 9 |
| 17 | -24.3599 | 0.38 | air |  |
| 18 | -34.7066 | 1.88 | 1.80518 / 25.35 | element 10 |
| 19 | -51.3329 | d19 | air |  |
| 20 | -55.9076 | 3.27 | 1.80518 / 25.35 | element 11 |
| 21 | -17.5684 | 0.17 | air |  |
| 22 | -26.1538 | 1.26 | 1.84042 / 43.35 | element 12 |
| 23 | -83.4784 | 4.23 | air |  |
| 24 | -12.376 | 1.51 | 1.77279 / 49.45 | element 13 |
| 25 | -81.5024 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.8046 | mm | 0.155 | printed | Table 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.4187 | mm | 0.2328276 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 69.0699 | mm | 0.276 | printed | Table 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 25.4782 | mm | 0.4144194 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 100.4655 | mm | 0.402 | printed | Table 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 41.0549 | mm | 0.602793 | printed | Table 2 in text.md |
| f_4 | focal length | position 4 | 146.9311 | mm | 0.6 | printed | Table 2 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 62.0188 | mm | 0.8815866 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light on the axis is not sharp: the edge of the beam meets the axis 0.8 mm (shortest focal
  length) to 3.9 mm (longest) in front of the focus. In embodiment 1 these errors are ten times
  smaller. The patent prints no aspheric terms; the weak lens behind the stop looks as if it had
  some. No single changed number explains it.
- The patent also gives more zoom positions between these, and how far the third group (surfaces 10
  and 11) moves toward the film for near objects: 1.324, 2.204, 2.9163 and 3.8368 mm for an object 1
  m from the film in the four positions. The table here gives 977 to 986 mm for them. The list of
  movements for a magnification of -1/30 repeats the numbers of table 1 and does not fit this lens.
- The glass of surface 6 is printed as 1.72825 / 25.80. Used here: 1.78472 / 25.80, a real glass
  (dense flint) with this Abbe number; 1.72825 belongs to 28.34 in table 1. As printed the focal
  length is 47 mm instead of 38.8 mm; now all four follow within 0.4 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
