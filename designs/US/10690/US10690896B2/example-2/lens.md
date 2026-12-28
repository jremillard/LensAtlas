# Zoom lens, 13 elements, 18.5 to 53.4 mm, f/3.64 to 5.84

- lens: US10690896B2/example-2
- source: US10690896B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.4
- f_number: 3.64 to 5.84
- half_field_deg: 40.3 to 15.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
device, and production method for variable magnification optical system". It has 13 elements and 2
aspheric surfaces. The focal length is 18.5 to 53.4 mm at f/3.64 to 5.84, with a half field of 40.3
to 15.36 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d8 | d10 | d15 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.64 | 40.305 | 35.5 | 6.1 | 5.11 | 0.95 | 6.85 | 40.477944 |
| 2 | 35 | 4.7 | 22.915 | 13 | 9.67 | 1.55 | 3.6 | 4.2 | 57.6442 |
| 3 | 53.4 | 5.84 | 15.36 | 3 | 10.06 | 1.15 | 6.5 | 1.3 | 74.64937 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.61 | 1.3 | 1.5168 / 63.88 | element 1 |
| 2 | 18.7 | 0.15 | 1.56093 / 36.64 | element 2 |
| 3 | 16.7 | 12.36 | air | asphere |
| 4 | -539.76 | 1.2 | 1.63854 / 55.34 | element 3 |
| 5 | 21.43 | 5 | 1.84666 / 23.78 | element 4 |
| 6 | 43.93 | d6 | air |  |
| 7 | 76.2 | 1.7 | 1.48749 / 70.31 | element 5 |
| 8 | -74.28 | d8 | air |  |
| 9 | -33.55 | 0.79 | 1.7725 / 49.62 | element 6 |
| 10 | -126.41 | d10 | air |  |
| 11 | 49.8 | 3.33 | 1.48749 / 70.31 | element 7 |
| 12 | -30.52 | 0.1 | air |  |
| 13 | 23.62 | 3.51 | 1.48749 / 70.31 | element 8 |
| 14 | -29.49 | 0.8 | 1.84666 / 23.8 | element 9 |
| 15 | -75.25 | d15 | air |  |
| 16 | infinity | 1.5 | air | stop |
| 17 | -51.95 | 2.42 | 1.7552 / 27.57 | element 10 |
| 18 | -15.57 | 0.9 | 1.70154 / 41.02 | element 11 |
| 19 | 45.98 | d19 | air |  |
| 20 | 96.48 | 1.37 | 1.52444 / 56.21 | element 12 |
| 21 | 88.5 | 1.5 | air | asphere |
| 22 | -58.97 | 2.38 | 1.5168 / 63.88 | element 13 |
| 23 | -21.7 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 1.72915E-05 | 4.86464E-08 | -1.24525E-10 | 4.71298E-13 |
| 21 | -1 | 3.10082E-05 | 1.62502E-09 | -1.149E-10 | 1.87133E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.47 | mm | 0.162 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.305 deg, position 1 | 14.25 | mm | 0.285 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 57.64 | mm | 0.231 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 74.61 | mm | 0.298 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- **Doubtful value** `ih_1` (calculated 14.7505): printed Y = 14.25 is the nominal image height, the
  same in every example, not the traced chief-ray height at 40.3 deg.
