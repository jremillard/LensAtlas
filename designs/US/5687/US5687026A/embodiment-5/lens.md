# Zoom lens, 16 elements, 200 to 400 mm, f/4

- lens: US5687026A/embodiment-5
- source: US5687026A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 200 to 400
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens capable of close range photography". It
has 16 elements with spherical surfaces only. The focal length is 200 to 400 mm at f/4. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d14 | d20 | d27 |
|---|---|---|---|---|---|---|
| 1 | 200 | 4 | not given | 19.09747 | 103.84734 | 214.084477 |
| 2 | 300 | 4 | not given | 35.02232 | 43.02611 | 258.978311 |
| 3 | 400 | 4 | not given | 20.25555 | 12.08045 | 304.687151 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 556.6699 | 5.6 | 1.90265 / 35.72 | element 1 |
| 2 | 182.4891 | 15.6 | 1.49782 / 82.52 | element 2 |
| 3 | -348.0021 | 0.7 | air |  |
| 4 | 196.9633 | 13.3 | 1.49782 / 82.52 | element 3 |
| 5 | -497.0185 | 28.90961 | air |  |
| 6 | 133.7195 | 5.6 | 1.86994 / 39.82 | element 4 |
| 7 | 106.4819 | 10 | 1.593189 / 67.87 | element 5 |
| 8 | 363.0432 | 4 | air |  |
| 9 | 955.5803 | 4.4 | 1.622801 / 57.03 | element 6 |
| 10 | 48.1582 | 10 | 1.80384 / 33.89 | element 7 |
| 11 | 98.8898 | 12 | air |  |
| 12 | -128.8526 | 4.4 | 1.620409 / 60.14 | element 8 |
| 13 | 230.4363 | 8.9 | 1.805182 / 25.41 | element 9 |
| 14 | 297.9689 | d14 | air |  |
| 15 | infinity | 7.1 | air | stop |
| 16 | -345.2112 | 4.4 | 1.6172 / 54.01 | element 10 |
| 17 | 257.6341 | 4.4 | air |  |
| 18 | -334.755 | 13.3 | 1.804109 / 46.54 | element 11 |
| 19 | -51.0355 | 3.6 | 1.622801 / 57.03 | element 12 |
| 20 | 211.2261 | d20 | air |  |
| 21 | 734.9501 | 18 | 1.603001 / 65.42 | element 13 |
| 22 | -54.0709 | 4 | 1.86994 / 39.82 | element 14 |
| 23 | -221.1085 | 2 | air |  |
| 24 | 1112.1401 | 13 | 1.49782 / 82.52 | element 15 |
| 25 | -93.2704 | 0.5 | air |  |
| 26 | 327.8607 | 8 | 1.58144 / 40.76 | element 16 |
| 27 | -1555.3522 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 200 | mm | 0.8 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 214.0865 | mm | 0.856 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 300 | mm | 1.2 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 214.0865 | mm | 0.856 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 400 | mm | 1.6 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 214.0865 | mm | 0.856 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 258.978),
  `bf_3` (calculated 304.687). The patent means something else, or the number was misread.
- Stop: the text puts it between the first and the second lens group; surface 15 is the plane
  surface there and moves with the second group.
- Bf: the patent prints the same back focus for all focal lengths. It fits only the shortest one.
  The first group is fixed and the third one moves, and with the calculated back focus the total
  length is the same at every position, so the printed value for the other positions is a misprint.
