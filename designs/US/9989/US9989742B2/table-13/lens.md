# Zoom lens, 12 elements, 7.2 to 13.61 mm, f/3.55 to 4.67

- lens: US9989742B2/table-13
- source: US9989742B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.2 to 13.61
- f_number: 3.55 to 4.67
- half_field_deg: 46 to 28.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, imaging device, and method for
manufacturing the optical system". It has 12 elements and 3 aspheric surfaces. The focal length is
7.2 to 13.61 mm at f/3.55 to 4.67, with a half field of 46 to 28.59 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d9 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 7.2 | 3.55 | 46 | 5.026 | 16.198 | 8.506 | 2.173175 |
| 2 | 9.2 | 3.89 | 38.985 | 9.224 | 9.548 | 10.958 | 2.173248 |
| 3 | 13.61 | 4.67 | 28.59 | 11.7 | 1.6 | 16.43 | 2.173413 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.3436 | 4.6806 | 1.5168 / 63.88 | element 1 |
| 2 | 45.8639 | d2 | air |  |
| 3 | 24.1612 | 1.6 | 1.69412 / 53.35 | element 2 |
| 4 | 9.1144 | 8.51 | air | asphere |
| 5 | -195.2351 | 1 | 1.77387 / 47.25 | element 3 |
| 6 | 13.4279 | 4.1 | air | asphere |
| 7 | 56.0101 | 1 | 1.49782 / 82.57 | element 4 |
| 8 | 13.4601 | 3.55 | 1.834 / 37.18 | element 5 |
| 9 | 103.3689 | d9 | air |  |
| 10 | 82.5542 | 1.35 | 1.58144 / 40.98 | element 6 |
| 11 | -46.0399 | 4.29 | air |  |
| 12 | infinity | 0.8 | air | stop |
| 13 | 14.9939 | 2 | 1.49782 / 82.57 | element 7 |
| 14 | -11.7422 | 0.8 | 1.744 / 44.8 | element 8 |
| 15 | 59.5219 | 1.33 | air |  |
| 16 | 16.1639 | 0.8 | 1.85026 / 32.35 | element 9 |
| 17 | 12.1436 | 3.15 | 1.5168 / 63.88 | element 10 |
| 18 | -18.4745 | 4.44 | air |  |
| 19 | 101.1717 | 4 | 1.49782 / 82.57 | element 11 |
| 20 | -10.0028 | 1 | 1.77387 / 47.25 | element 12 |
| 21 | -63.0947 | d21 | air | asphere |
| 22 | infinity | 2.79 | 1.5168 / 64.11 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -2.1413 | 2.77199E-04 | -1.54599E-06 | 1.54168E-08 | -7.92362E-11 |
| 6 | -5.2267 | 3.16984E-04 | -1.834E-06 | 2.26955E-08 | -7.17311E-11 |
| 21 | -0.2452 | 1.53565E-04 | 6.44429E-07 | 1.23132E-08 | -1.03969E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.173 | mm | 0.00869 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.0 deg, position 1 | 8 | mm | 0.16 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 9.2 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.173 | mm | 0.00869 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 38.985 deg, position 2 | 8 | mm | 0.16 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 13.61 | mm | 0.0544 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.173 | mm | 0.00869 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 28.59 deg, position 3 | 8 | mm | 0.16 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants.
- **Doubtful value** `ih_1` (calculated 7.34218): besides the conic error, the land 2ω (92.00)
  repeats the underwater values; Y=8 at f=7.2 needs a half field near 48 deg.
- **Doubtful values** `ih_2` (calculated 7.49873), `ih_3` (calculated 7.52735): the printed height
  may be that of the image sensor, or a rounded field angle.
