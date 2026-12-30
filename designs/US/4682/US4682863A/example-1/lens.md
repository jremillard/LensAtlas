# Micrographic lens, 10 elements, 40.4 mm, f/5.6, 1/30

- lens: US4682863A/example-1
- source: US4682863A
- example: TABLE in text.md
- type: micrographic lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 40.44
- f_number: 5.6
- half_field_deg: 33
- magnification: -1/30
- wavelength_um: 0.5876
- reading: AI

## Description

A very wide lens by 3M for microfilm. It makes a picture of a large engineering drawing 30 times
smaller on 35 mm film, or enlarges the film 30 times. It has 10 elements with spherical surfaces
only.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1197.054 from surface 1.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.913 | 11.63 | 1.48749 / 70.1 | element 1 |
| 2 | 38.199 | 11.37 | air |  |
| 3 | 40.073 | 8.58 | 1.48749 / 70.1 | element 2 |
| 4 | 24.243 | 34.29 | air |  |
| 5 | 26.899 | 9.68 | 1.726 / 53.5 | element 3 |
| 6 | -28.461 | 3.97 | 1.70154 / 41.2 | element 4 |
| 7 | 83.38 | 1.43 | air |  |
| 8 | 83.38 | 5.55 | 1.713 / 53.8 | element 5 |
| 9 | -64.61 | 0.87 | air |  |
| 10 | infinity | 0.96 | air | stop |
| 11 | -33.828 | 1.58 | 1.51454 / 54.7 | element 6 |
| 12 | infinity | 0.25 | air |  |
| 13 | -441.682 | 5.96 | 1.56384 / 60.7 | element 7 |
| 14 | -9.403 | 5.73 | 1.66446 / 35.7 | element 8 |
| 15 | -26.506 | 14.03 | air |  |
| 16 | -17.896 | 3.5 | 1.53172 / 48.9 | element 9 |
| 17 | 101.558 | 5.52 | 1.60342 / 38 | element 10 |
| 18 | -59.392 | 12.21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40.44 | mm | 0.162 | printed | TABLE in text.md |
| bf | paraxial focus from the last surface |  | 12.21 | mm | 0.24264 | printed | TABLE in text.md |
| m | magnification |  | -0.03333 |  | 0.003 | printed | example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop has an opening of 7.88 mm. The table numbers it as element 11 between R_9 and R_10; it is
  a row of its own here, so the later surfaces count one higher than in the patent.
- The lens fits the printed numbers to 0.01 mm: focal length 40.441 (printed 40.44), image distance
  12.209 (printed 12.21).
- The table was read by an AI from the text of the patent and traced before it was taken.
