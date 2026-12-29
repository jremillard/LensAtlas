# Zoom lens, 9 elements, 10.3 to 29.1 mm, f/3.56 to 5.66

- lens: US9939621B2/example-4
- source: US9939621B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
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
manufacturing the zoom lens". It has 9 elements and 7 aspheric surfaces. The focal length is 10.3 to
29.1 mm at f/3.56 to 5.66, with a half field of 38.5 to 15.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 3.56 | 38.5 | 18.449 | 1.6 | 5.178 | 13.294062 |
| 2 | 18.719 | not given | not given | 7.402 | 6.578 | 7.477 | 13.287802 |
| 3 | 29.1 | 5.66 | 15.7 | 2.629 | 12.02 | 10.578 | 13.278556 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.318 | 0.8 | 1.603 / 65.44 | element 1 |
| 2 | 10.056 | 2.861 | air |  |
| 3 | 143.575 | 1 | 1.623 / 58.163 | element 2, asphere |
| 4 | 14.071 | 0.423 | air | asphere |
| 5 | 11.12 | 2.3 | 2.001 / 25.455 | element 3 |
| 6 | 15.538 | d6 | air |  |
| 7 | 13.167 | 0.8 | 1.689 / 31.16 | element 4, asphere |
| 8 | 10.273 | 2.367 | 1.498 / 82.57 | element 5 |
| 9 | -30.189 | 1.5 | air |  |
| 10 | infinity | 2.779 | air | stop |
| 11 | 18.41 | 0.8 | 1.583 / 46.422 | element 6 |
| 12 | 7.012 | 3.193 | 1.498 / 82.57 | element 7 |
| 13 | -30.652 | d13 | air |  |
| 14 | 63.684 | 0.8 | 1.623 / 58.163 | element 8, asphere |
| 15 | 11.5 | d15 | air | asphere |
| 16 | -27.536 | 2.9 | 1.583 / 59.46 | element 9, asphere |
| 17 | -11.202 | d17 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -8.371E-07 | 3.721E-06 | -2.59E-08 | 0 |
| 4 | 0 | -4.169E-06 | 3.663E-06 | 6.939E-09 | -4.421E-10 |
| 7 | 0 | -7.051E-05 | -5.833E-07 | 3.934E-08 | -8.656E-10 |
| 14 | 0 | 5.363E-04 | -1.981E-05 | 3.911E-07 | -5.635E-09 |
| 15 | 0 | 7.643E-04 | -1.714E-05 | 1.457E-07 | 0 |
| 16 | 0 | 7.12E-05 | 3.106E-06 | -5.397E-08 | 2.399E-10 |
| 17 | 0 | 9.425E-05 | 2.054E-06 | -2.025E-08 | 1.922E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.299 | mm | 0.0532 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.5 deg, position 1 | 8.19 | mm | 0.164 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 18.719 | mm | 0.0749 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.299 | mm | 0.0532 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.299 | mm | 0.0532 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.7 deg, position 3 | 8.19 | mm | 0.164 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Image height 8.19 mm at position 2: no field angle is given for it.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful values** `ih_1` (calculated 7.73522), `ih_3` (calculated 8.52266): the printed height
  is that without distortion.
- Field: the patent prints this height for every position.
