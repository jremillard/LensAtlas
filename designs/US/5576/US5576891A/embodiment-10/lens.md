# Zoom lens, 7 elements, 39.135 to 101.761 mm

- lens: US5576891A/embodiment-10
- source: US5576891A
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.135 to 101.761
- f_number: not given
- half_field_deg: 28.4 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements
with spherical surfaces only. The focal length is 39.135 to 101.761 mm, with a half field of 28.4 to
12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 39.135 | not given | 28.4 | 16.41 | 7.677041 |
| 2 | 63.125 | not given | not given | 7.82 | 32.041268 |
| 3 | 101.761 | not given | 12 | 2.5 | 70.906209 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.276 | 2.04 | 1.8061 / 40.73 | element 1 |
| 2 | 40.701 | 2.57 | air |  |
| 3 | -15.416 | 1.5 | 1.883 / 40.8 | element 2 |
| 4 | 22.883 | 5 | 1.56883 / 56.04 | element 3 |
| 5 | -13.978 | 1.02 | air |  |
| 6 | 33.098 | 3.37 | 1.48749 / 70.44 | element 4 |
| 7 | -25.635 | 0.5 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -59.982 | 3.27 | 1.837 / 35.34 | element 5 |
| 10 | -18.865 | 1.6 | air |  |
| 11 | -17.23 | 1.5 | 1.835 / 42.98 | element 6 |
| 12 | -227.038 | 3.59 | air |  |
| 13 | -16.063 | 1.5 | 1.48749 / 70.44 | element 7 |
| 14 | -51.106 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.135 | mm | 0.157 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 63.125 | mm | 0.253 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 101.761 | mm | 0.407 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 62.771), `f_3`
  (calculated 100.598). The patent means something else, or the number was misread.
