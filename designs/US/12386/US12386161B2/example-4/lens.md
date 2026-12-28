# Telephoto lens, 16 elements, 198 mm, f/2.05

- lens: US12386161B2/example-4
- source: US12386161B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 198
- f_number: 2.05
- half_field_deg: 6.24
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus having the same including five lens units of +−++− or +−−+− refractive powers". It has 16
elements and 3 aspheric surfaces. The focal length is 198 mm at f/2.05, with a half field of 6.24
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.24 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 174.54 | 5 | 1.59349 / 67 | element 1 |
| 2 | 289.447 | 0.2 | air |  |
| 3 | 98.775 | 13.84 | 1.43387 / 95.1 | element 2 |
| 4 | 1295.204 | 0.2 | air |  |
| 5 | 84.449 | 9.87 | 1.497 / 81.5 | element 3 |
| 6 | 232.436 | 0.2 | air |  |
| 7 | 73.986 | 17.37 | 1.497 / 81.5 | element 4 |
| 8 | -295.998 | 2 | 1.8707 / 40.7 | element 5 |
| 9 | 69.37 | 4.61 | air |  |
| 10 | 70.644 | 6.3 | 1.497 / 81.5 | element 6 |
| 11 | 177.413 | 4.82 | air |  |
| 12 | 478.926 | 4.01 | 1.94594 / 18 | element 7 |
| 13 | -478.755 | 0.2 | air |  |
| 14 | 148.546 | 3 | 1.804 / 46.5 | element 8 |
| 15 | 46.627 | 24.36 | air |  |
| 16 | infinity | 4.56 | air | stop |
| 17 | -79.969 | 1.4 | 1.7725 / 49.6 | element 9 |
| 18 | 800 | 6.02 | 1.51742 / 52.4 | element 10 |
| 19 | -53.956 | 14.09 | air |  |
| 20 | 41.447 | 4.25 | 1.834 / 37.2 | element 11 |
| 21 | 225.784 | 1.4 | 1.84666 / 23.8 | element 12 |
| 22 | 51.524 | 3.72 | air |  |
| 23 | -230.448 | 4.98 | 1.7645 / 49.1 | element 13, asphere |
| 24 | -69.264 | 1 | air | asphere |
| 25 | -106.542 | 1.49 | 1.84666 / 23.8 | element 14 |
| 26 | -80.086 | 1.2 | 1.497 / 81.5 | element 15 |
| 27 | 39.19 | 7.26 | air |  |
| 28 | 55.08 | 3.12 | 1.58313 / 59.4 | element 16 |
| 29 | 88.761 | 38.05 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 23 | 0 | -9.23397E-06 | -6.40417E-09 | -9.52243E-12 |
| 24 | 0 | -7.11589E-06 | -4.70098E-09 | -6.63629E-12 |
| 29 | 0 | -6.7498E-07 | -3.4542E-10 | -7.82351E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 198 | mm | 0.792 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.05 | mm | 0.152 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 6.24 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 22.1058): the printed height is that without distortion.
