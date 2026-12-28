# Zoom lens, 13 elements, 18.5 to 53.4 mm, f/3.64 to 5.88

- lens: US10690896B2/example-1
- source: US10690896B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.4
- f_number: 3.64 to 5.88
- half_field_deg: 40.3 to 15.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
device, and production method for variable magnification optical system". It has 13 elements and 2
aspheric surfaces. The focal length is 18.5 to 53.4 mm at f/3.64 to 5.88, with a half field of 40.3
to 15.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d8 | d10 | d16 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.64 | 40.3 | 33.51 | 6.23 | 2.96 | 1.7 | 9.07 | 43.860582 |
| 2 | 35 | 4.62 | 22.92 | 11.32 | 7.18 | 2 | 5.67 | 5.1 | 59.944811 |
| 3 | 53.4 | 5.88 | 15.35 | 3.41 | 7.4 | 1.78 | 9.57 | 1.2 | 75.84182 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.72 | 2 | 1.58913 / 61.22 | element 1 |
| 2 | 18.88 | 0.17 | 1.56093 / 36.64 | element 2 |
| 3 | 17.05 | 9.35 | air | asphere |
| 4 | 240.48 | 1.4 | 1.62299 / 58.12 | element 3 |
| 5 | 17.63 | 5 | 1.84666 / 23.8 | element 4 |
| 6 | 32.74 | d6 | air |  |
| 7 | 164.19 | 1.65 | 1.48749 / 70.31 | element 5 |
| 8 | -48.23 | d8 | air |  |
| 9 | -30.49 | 0.8 | 1.7725 / 49.62 | element 6 |
| 10 | -87.64 | d10 | air |  |
| 11 | 46.43 | 3.05 | 1.48749 / 70.31 | element 7 |
| 12 | -31.99 | 0.1 | air |  |
| 13 | 25.5 | 4.2 | 1.48749 / 70.31 | element 8 |
| 14 | -25.5 | 0.8 | 1.84666 / 23.8 | element 9 |
| 15 | -60.79 | 0.75 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | -43.88 | 2.27 | 1.7552 / 27.57 | element 10 |
| 18 | -13.9 | 0.8 | 1.70154 / 41.02 | element 11 |
| 19 | 38.98 | d19 | air |  |
| 20 | 81.93 | 1.3 | 1.52444 / 56.21 | element 12 |
| 21 | 91.62 | 1.6 | air | asphere |
| 22 | -179.92 | 2.3 | 1.5168 / 63.88 | element 13 |
| 23 | -21.95 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 1.43618E-05 | 3.23919E-08 | -6.25295E-11 | 2.95784E-13 |
| 21 | -1 | 2.4315E-05 | -6.35221E-09 | 2.2476E-10 | -3.95108E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.85 | mm | 0.175 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.3 deg, position 1 | 14.25 | mm | 0.285 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 59.92 | mm | 0.24 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 75.82 | mm | 0.303 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- **Doubtful value** `ih_1` (calculated 14.7494): with A8/A10 restored the real chief ray at 40.3
  deg falls at about 14.75 mm; the printed Y = 14.25 is the nominal image height (same for every
  zoom example).
