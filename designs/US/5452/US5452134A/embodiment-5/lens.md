# Zoom lens, 7 elements, 36 to 77.8 mm, f/4.1 to 5.75

- lens: US5452134A/embodiment-5
- source: US5452134A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36 to 77.8
- f_number: 4.1 to 5.75
- half_field_deg: 32.25 to 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens of two-unit construction". It has 7
elements with spherical surfaces only. The focal length is 36 to 77.8 mm at f/4.1 to 5.75, with a
half field of 32.25 to 15.5 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.05 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 |
|---|---|---|---|---|---|
| 1 | 36 | 4.1 | 32.25 | 29.65441 | 48.904369 |
| 2 | 77.8 | 5.75 | 15.5 | 3.40037 | 80.820311 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.1176 | 1.6 | 1.796681 / 45.37 | element 1 |
| 2 | 19.0548 | 7.0156 | air |  |
| 3 | 27.331 | 2.5 | 1.860741 / 23.01 | element 2 |
| 4 | 44.3481 | d4 | air |  |
| 5 | 45.8539 | 2 | 1.5168 / 64.1 | element 3 |
| 6 | 1876.9512 | 0.1 | air |  |
| 7 | 28.1454 | 2.5 | 1.622801 / 57.03 | element 4 |
| 8 | 88.0612 | 0.1 | air |  |
| 9 | 23.2854 | 5 | 1.60311 / 60.64 | element 5 |
| 10 | -43.8658 | 5.5 | 1.80384 / 33.89 | element 6 |
| 11 | 16.6905 | 1.8308 | air |  |
| 12 | -171.2797 | 2.3 | 1.79631 / 40.9 | element 7 |
| 13 | -33.8193 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 48.90393 | mm | 0.196 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 77.8 | mm | 0.311 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.90393 | mm | 0.196 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 80.8203). The
  patent means something else, or the number was misread.
