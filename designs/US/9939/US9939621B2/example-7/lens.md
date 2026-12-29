# Zoom lens, 10 elements, 10.3 to 29.1 mm, f/3.56 to 5.66

- lens: US9939621B2/example-7
- source: US9939621B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 29.1
- f_number: 3.56 to 5.66
- half_field_deg: 38.5 to 15.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and method for
manufacturing the zoom lens". It has 10 elements and 7 aspheric surfaces. The focal length is 10.3
to 29.1 mm at f/3.56 to 5.66, with a half field of 38.5 to 15.7 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given for every position. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 8.19.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 3.56 | 38.5 | 19.255 | 1.6 | 3.777 | 13.25317 |
| 2 | 20.356 | not given | not given | 6.343 | 6.867 | 7.568 | 13.213846 |
| 3 | 29.1 | 5.66 | 15.7 | 2.342 | 10.96 | 10.723 | 13.172665 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.983 | 0.8 | 1.603 / 65.44 | element 1 |
| 2 | 9.505 | 3.797 | air |  |
| 3 | 105 | 1 | 1.623 / 58.163 | element 2, asphere |
| 4 | 15.558 | 0.1 | air | asphere |
| 5 | 12.387 | 2.3 | 2.001 / 25.455 | element 3 |
| 6 | 17.35 | d6 | air |  |
| 7 | 17.524 | 2.569 | 1.623 / 58.163 | element 4, asphere |
| 8 | -10.281 | 0.8 | 1.603 / 38.028 | element 5 |
| 9 | -57.158 | 1.5 | air |  |
| 10 | infinity | 2.772 | air | stop |
| 11 | 18.079 | 0.8 | 1.583 / 46.422 | element 6 |
| 12 | 6.987 | 3 | 1.498 / 82.57 | element 7 |
| 13 | -30.422 | d13 | air |  |
| 14 | 67.175 | 0.8 | 1.623 / 58.163 | element 8 |
| 15 | 11.2 | d15 | air |  |
| 16 | -36.612 | 2.616 | 1.583 / 59.46 | element 9, asphere |
| 17 | -12.977 | 0.3 | air | asphere |
| 18 | 1000 | 1.115 | 1.583 / 59.46 | element 10, asphere |
| 19 | -210.703 | d19 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.815E-04 | 4.949E-06 | -2.802E-08 | 0 |
| 4 | 0 | -2.152E-04 | 4.869E-06 | -9.757E-09 | -2.834E-10 |
| 7 | 0 | -5.84E-05 | -1.272E-06 | 8.962E-08 | -2.229E-09 |
| 16 | 0 | 2.682E-06 | 4.729E-06 | -1.432E-07 | 1.899E-09 |
| 17 | 0 | 1.508E-04 | 2.729E-06 | -7.215E-08 | 0 |
| 18 | 0 | 7.33E-05 | 1.194E-06 | -2.778E-08 | 2.807E-11 |
| 19 | 0 | 7.834E-05 | 1.005E-06 | -1.24E-08 | -1.054E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.299 | mm | 0.0532 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.5 deg, position 1 | 8.19 | mm | 0.164 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 20.356 | mm | 0.0814 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.299 | mm | 0.0532 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.299 | mm | 0.0532 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.7 deg, position 3 | 8.19 | mm | 0.164 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Image height 8.19 mm at position 2: no field angle is given for it.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful values** `ih_1` (calculated 7.91948), `ih_3` (calculated 7.25058): the printed height
  is that without distortion.
- **Doubtful values** `bf_2` (calculated 13.2138), `bf_3` (calculated 13.1727): printed BF is
  nominal; paraxial focus of the printed (3-decimal index) data differs slightly at this position.
- Field: the patent prints this height for every position.
