# Zoom lens for a small image sensor, 6 elements, 5.14 to 8.46 mm

- lens: US5875059A/table-2
- source: US5875059A
- example: Table 2A in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.14 to 8.46
- f_number: 4.01 to 5.29
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Variable focal length lens system having a
divergent front lens unit". It has 4 elements and 2 aspheric surfaces. The focal length is 5.14 to
8.46 mm at f/4.01 to 5.29. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 5.14 | 4.01 | not given | 6.491 | 2.258 | 0.8458473 |
| 2 | 8.46 | 5.29 | not given | 2.805 | 5.944 | 0.6074232 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.432 | 1.4 | 1.62 / 60.3 | element 1, asphere |
| 2 | 3.714 | d2 | air |  |
| 3 | 6.993 | 1.635 | 1.8 / 46.5 | element 2 |
| 4 | -25.576 | 2.407 | air |  |
| 5 | infinity | 1.111 | air | stop |
| 6 | -103.7344 | 0.9 | 1.84 / 23.8 | element 3, asphere |
| 7 | 6.287 | 2.493 | 1.62 / 53.1 | element 4 |
| 8 | -6.287 | d8 | air |  |
| 9 | infinity | 3.02 | 1.54 / 70.1 | plate |
| 10 | infinity | 0.729 | air |  |
| 11 | infinity | 0.762 | 1.53 / 61.3 | plate |
| 12 | infinity | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 5.74E-04 | -1.3153E-05 | 5.8848E-07 |
| 6 | 0 | -1.694E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.14 | mm | 0.0206 | printed | Table 2A in text.md |
| f_2 | focal length | position 2 | 8.46 | mm | 0.0338 | printed | Table 2A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices of refraction with two decimals only. Because of this the calculated
  focal lengths are up to 2 percent off the printed ones.
- The two plates behind the lenses are parts of the camera with an image sensor.
- The table prints curvatures C = 1/radius for the aspheric surfaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
