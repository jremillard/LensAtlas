# Zoom lens, 13 elements, 4.53 to 35.72 mm, f/1.65 to 5

- lens: US10330901B2/embodiment-3
- source: US10330901B2
- example: Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.53 to 35.72
- f_number: 1.65 to 5
- half_field_deg: 67.6 to 8.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus having the
zoom lens and image pickup system having the zoom lens". It has 13 elements and 4 aspheric surfaces.
The focal length is 4.53 to 35.72 mm at f/1.65 to 5, with a half field of 67.6 to 8.59 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d16 | d20 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 4.53 | 1.65 | 67.6 | 48.38 | 2.88 | 1.76 | 7.96 |
| 2 | 10.06 | 2.75 | 30.5 | 30.33 | 5.4 | 22.1 | 3.13 |
| 3 | 35.72 | 5 | 8.59 | 3.27 | 21.63 | 32.95 | 3.13 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.07 | 1.9 | 1.91082 / 35.3 | element 1 |
| 2 | 18.85 | 7.76 | air |  |
| 3 | 40.829 | 1.2 | 1.7725 / 49.6 | element 2 |
| 4 | 14.396 | 10.26 | air |  |
| 5 | -43.669 | 1 | 1.59522 / 67.7 | element 3 |
| 6 | 46.375 | 0.11 | air |  |
| 7 | 29.53 | 2.16 | 1.99692 / 16.4 | element 4 |
| 8 | 52.638 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 21.027 | 3.93 | 1.88202 / 37.2 | element 5, asphere |
| 11 | -72.219 | 1.74 | air | asphere |
| 12 | 32.095 | 1.94 | 1.59522 / 67.7 | element 6 |
| 13 | -92.409 | 0.5 | 1.85478 / 24.8 | element 7 |
| 14 | 15.628 | 1.18 | air |  |
| 15 | 24.058 | 3.25 | 1.497 / 81.5 | element 8 |
| 16 | -20.558 | d16 | air |  |
| 17 | -15.753 | 0.5 | 1.6935 / 53.2 | element 9, asphere |
| 18 | 22.352 | 4.25 | air | asphere |
| 19 | -29.079 | 2.54 | 1.6968 / 55.5 | element 10 |
| 20 | -13.891 | d20 | air |  |
| 21 | 18.294 | 3.86 | 1.59522 / 67.7 | element 11 |
| 22 | 568.155 | 0.11 | air |  |
| 23 | 51.026 | 3.84 | 1.59522 / 67.7 | element 12 |
| 24 | -23.614 | 0.55 | 1.84666 / 23.9 | element 13 |
| 25 | -72.348 | d25 | air |  |
| 26 | infinity | 1.75 | 1.51633 / 64.1 |  |
| 27 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -0.817693 | 9.93822E-06 | -1.05638E-07 | 2.47774E-09 | -1.65865E-12 |
| 11 | 0 | 3.43433E-05 | -1.23121E-07 | 2.38719E-09 | 0 |
| 17 | 0 | -4.60533E-05 | 2.55474E-06 | -3.99155E-08 | 0 |
| 18 | 1.38096 | -8.97568E-05 | 1.90093E-06 | -3.42449E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.53 | mm | 0.0181 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.51 | mm | 0.038 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 67.6 deg, position 1 | 5.5 | mm | 0.11 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 10.06 | mm | 0.0402 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.69 | mm | 0.0188 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 30.5 deg, position 2 | 5.5 | mm | 0.11 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 35.72 | mm | 0.143 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.68 | mm | 0.0187 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.59 deg, position 3 | 5.5 | mm | 0.11 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_3` (calculated 4.69939): printed BF 4.68 is d25+plate/n+0.40; the paraxial
  focus of the rounded data is 4.70.
