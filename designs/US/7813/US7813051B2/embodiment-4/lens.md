# Zoom lens, 20 elements, 25.75 to 340 mm, f/3.6 to 5.8

- lens: US7813051B2/embodiment-4
- source: US7813051B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.75 to 340
- f_number: 3.6 to 5.8
- half_field_deg: 30.1 to 2.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "High zoom-ratio zoom lens system". It has 20
elements with spherical surfaces only. The focal length is 25.75 to 340 mm at f/3.6 to 5.8, with a
half field of 30.1 to 2.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 14, at the distance s14 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d22 | d29 | s14 | d35 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 25.75 | 3.6 | 30.1 | 1.5 | 34.04 | 10.06 | 2 | 33.04 | 39.16646 |
| 2 | 100 | 5.1 | 8 | 52.65 | 14.77 | 5.17 | 5.13 | 13.77 | 65.864562 |
| 3 | 340 | 5.8 | 2.4 | 86.83 | 3 | 1.86 | 2.54 | 2 | 77.047155 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.196 | 2.8 | 1.834 / 37.2 | element 1 |
| 2 | 73.725 | 0.1 | air |  |
| 3 | 72.274 | 10.5 | 1.497 / 81.6 | element 2 |
| 4 | -515.39 | 0.2 | air |  |
| 5 | 70.96 | 8 | 1.497 / 81.6 | element 3 |
| 6 | 282.274 | d6 | air |  |
| 7 | 43.695 | 1.3 | 1.804 / 46.6 | element 4 |
| 8 | 21.103 | 4.1 | air |  |
| 9 | 217.727 | 1.2 | 1.788 / 47.4 | element 5 |
| 10 | 20.948 | 5 | 1.72825 / 28.5 | element 6 |
| 11 | 85.392 | 3.4 | air |  |
| 12 | -28.656 | 1.2 | 1.7725 / 49.6 | element 7 |
| 13 | 27.094 | 3.4 | 1.80518 / 25.4 | element 8 |
| 14 | -518.861 | d14 | air |  |
| 15 | 29.598 | 3.8 | 1.60311 / 60.7 | element 9 |
| 16 | -64.088 | 0.1 | air |  |
| 17 | 44.491 | 3.7 | 1.497 / 81.6 | element 10 |
| 18 | -41.158 | 1.2 | 1.78472 / 25.7 | element 11 |
| 19 | -381.981 | 2 | air |  |
| 20 | -36.528 | 1.2 | 1.72342 / 38 | element 12 |
| 21 | 19.398 | 5 | 1.76182 / 26.6 | element 13 |
| 22 | 113.323 | d22 | air |  |
| 23 | -851.956 | 4.6 | 1.51742 / 52.4 | element 14 |
| 24 | -30.368 | 0.1 | air |  |
| 25 | 64.183 | 2.7 | 1.618 / 63.4 | element 15 |
| 26 | -169.361 | 0.1 | air |  |
| 27 | 27.208 | 5.2 | 1.48749 / 70.2 | element 16 |
| 28 | -24.991 | 1.2 | 1.801 / 35 | element 17 |
| 29 | 125.87 | d29 | air |  |
| 30 | -85.123 | 1.2 | 1.804 / 46.6 | element 18 |
| 31 | 39.006 | 2 | air |  |
| 32 | 559.13 | 1.2 | 1.8061 / 40.9 | element 19 |
| 33 | 30.043 | 0.1 | air |  |
| 34 | 27.92 | 5 | 1.6727 / 32.1 | element 20 |
| 35 | -48.992 | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.75 | mm | 0.103 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 340 | mm | 1.36 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 100.953). The
  patent means something else, or the number was misread.
- Stop: the text puts it 1.00 in front of surface 15. The column s14 is d14 less 1.00.
- **Doubtful: d22 at position 2.** The patent prints 5.17, which gives a focal length of 100.95 and
  a back focus of 65.86 instead of the printed 100.00 and 65.47. With 5.73 both agree.
