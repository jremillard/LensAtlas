# Zoom lens for a small image sensor, 6 elements, 4.6 to 7.57 mm

- lens: US5875059A/table-4
- source: US5875059A
- example: Table 4A in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.6 to 7.57
- f_number: 4 to 5.29
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Variable focal length lens system having a
divergent front lens unit". It has 4 elements and 3 aspheric surfaces. The focal length is 4.6 to
7.57 mm at f/4 to 5.29. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 4.6 | 4 | not given | 6.785 | 2.448 | 0.9861465 |
| 2 | 7.57 | 5.29 | not given | 3.196 | 6.035 | 0.9280258 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.8189 | 1.4 | 1.62 / 60.3 | element 1, asphere |
| 2 | 3.327 | d2 | air |  |
| 3 | 9.7943 | 1.591 | 1.8 / 46.5 | element 2, asphere |
| 4 | -9.7943 | 2.236 | air | asphere |
| 5 | infinity | 0.485 | air | stop |
| 6 | 65.666 | 0.93 | 1.78 / 26.1 | element 3 |
| 7 | 3.773 | 0.098 | air |  |
| 8 | 4.55 | 2.73 | 1.51 / 64.2 | element 4 |
| 9 | -4.55 | d9 | air |  |
| 10 | infinity | 3.02 | 1.54 / 70.1 | plate |
| 11 | infinity | 0.729 | air |  |
| 12 | infinity | 0.762 | 1.53 / 61.3 | plate |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 6.841735E-04 | -1.554377E-06 | 0 |
| 3 | 0 | -3.229992E-04 | 1.919266E-05 | -3.626567E-08 |
| 4 | 0 | 3.229992E-04 | -1.919266E-05 | 3.626567E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6 | mm | 0.0184 | printed | Table 4A in text.md |
| f_2 | focal length | position 2 | 7.57 | mm | 0.0303 | printed | Table 4A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices of refraction with two decimals only. Because of this the calculated
  focal lengths are up to 2 percent off the printed ones.
- The two plates behind the lenses are parts of the camera with an image sensor.
- The table prints curvatures C = 1/radius for the aspheric surfaces.
- The table prints C = 0.1021 for S4. The text says that S3 and S4 are the same surface seen from
  two sides, so -0.1021 is used; then the focal lengths follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
