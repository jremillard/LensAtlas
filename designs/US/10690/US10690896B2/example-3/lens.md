# Zoom lens, 13 elements, 18.5 to 53.4 mm, f/3.64 to 5.88

- lens: US10690896B2/example-3
- source: US10690896B2
- example: Example 3, TABLE-US-00003 in text.md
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
| 1 | 18.5 | 3.64 | 40.295 | 33.91 | 5.54 | 2.36 | 1.7 | 9.61 | 43.816166 |
| 2 | 35 | 4.6 | 22.9 | 11.51 | 6.25 | 1.94 | 5.75 | 5.26 | 59.611991 |
| 3 | 53.4 | 5.88 | 15.345 | 3.67 | 6.51 | 1.78 | 9.71 | 1.2 | 75.453191 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.69 | 2 | 1.58913 / 61.22 | element 1 |
| 2 | 20.75 | 0.17 | 1.56093 / 36.64 | element 2 |
| 3 | 19 | 9.65 | air | asphere |
| 4 | 416.05 | 1.4 | 1.60311 / 60.69 | element 3 |
| 5 | 17.31 | 5.19 | 1.84666 / 23.8 | element 4 |
| 6 | 28.95 | d6 | air |  |
| 7 | -396.42 | 1.63 | 1.48749 / 70.31 | element 5 |
| 8 | -34.31 | d8 | air |  |
| 9 | -24.55 | 0.8 | 1.7725 / 49.62 | element 6 |
| 10 | -67.66 | d10 | air |  |
| 11 | 53.51 | 2.86 | 1.60311 / 60.69 | element 7 |
| 12 | -36.03 | 0.1 | air |  |
| 13 | 26.08 | 4.26 | 1.48749 / 70.31 | element 8 |
| 14 | -23.14 | 0.8 | 1.84666 / 23.8 | element 9 |
| 15 | -52.27 | 0.75 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | -45.51 | 2.28 | 1.84666 / 23.8 | element 10 |
| 18 | -14.24 | 0.8 | 1.7495 / 35.25 | element 11 |
| 19 | 41.61 | d19 | air |  |
| 20 | 100 | 1.3 | 1.52444 / 56.21 | element 12 |
| 21 | 97.03 | 1.55 | air | asphere |
| 22 | -306.68 | 2.44 | 1.48749 / 70.31 | element 13 |
| 23 | -21.59 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 9.56997E-06 | 2.46213E-08 | -3.67381E-11 | 1.68777E-13 |
| 21 | -1 | 2.66274E-05 | 2.95181E-08 | -8.46694E-11 | -4.35134E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.82 | mm | 0.175 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.295 deg, position 1 | 14.25 | mm | 0.285 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 59.63 | mm | 0.239 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 75.47 | mm | 0.302 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- **Doubtful value** `ih_1` (calculated 14.7503): with A8/A10 restored the real chief ray at 40.3
  deg falls at about 14.75 mm; the printed Y = 14.25 is the nominal image height (same for every
  zoom example).
