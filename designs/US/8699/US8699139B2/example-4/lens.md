# Telephoto lens, 17 elements, 122.692 mm, f/2.5

- lens: US8699139B2/example-4
- source: US8699139B2
- example: Practical Example 4, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 122.692
- f_number: 2.5
- half_field_deg: 9.26
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Konica Minolta Advanced Layers, Inc. from the patent "Variable-focal-length
projection lens system and projection apparatus". It has 17 elements with spherical surfaces only.
The focal length is 122.692 mm at f/2.5, with a half field of 9.26 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 45000 from surface 1.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.255 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 401.263 | 9.097 | 1.80611 / 40.73 | element 1 |
| 2 | 154.729 | 5.126 | air |  |
| 3 | 154.947 | 24.748 | 1.618 / 63.39 | element 2 |
| 4 | -833.999 | 6.801 | air |  |
| 5 | 186.668 | 12 | 1.48749 / 70.44 | element 3 |
| 6 | 308.062 | 112.625 | air |  |
| 7 | 256.321 | 3.24 | 1.497 / 81.6 | element 4 |
| 8 | 59.936 | 17.391 | air |  |
| 9 | -230.55 | 4.091 | 1.43875 / 94.93 | element 5 |
| 10 | 92.239 | 2.549 | air |  |
| 11 | 76.57 | 6.003 | 1.7859 / 43.93 | element 6 |
| 12 | 129.457 | 12.734 | air |  |
| 13 | -70.533 | 3 | 1.62588 / 35.74 | element 7 |
| 14 | 692.645 | 8.145 | air |  |
| 15 | 6898.211 | 6.396 | 1.883 / 40.8 | element 8 |
| 16 | -97.223 | 5.321 | air |  |
| 17 | -83.981 | 3 | 1.56732 / 42.84 | element 9 |
| 18 | 303.707 | 7.476 | air |  |
| 19 | -217.527 | 4.925 | 1.834 / 37.34 | element 10 |
| 20 | -136.912 | 2.5 | air |  |
| 21 | 174.938 | 5.813 | 1.834 / 37.34 | element 11 |
| 22 | -297.909 | 2.405 | air |  |
| 23 | infinity | 65.629 | air | stop |
| 24 | -105.262 | 3 | 1.7859 / 43.93 | element 12 |
| 25 | 144.951 | 3.534 | air |  |
| 26 | 306.172 | 9.76 | 1.43875 / 94.93 | element 13 |
| 27 | -93.064 | 0.1 | air |  |
| 28 | 102.509 | 12.666 | 1.497 / 81.6 | element 14 |
| 29 | -187.173 | 13.923 | air |  |
| 30 | 135.688 | 4.5 | 1.7859 / 43.93 | element 15 |
| 31 | 71.729 | 3.817 | air |  |
| 32 | 83.258 | 10 | 1.497 / 81.6 | element 16 |
| 33 | -391.124 | 23.979 | air |  |
| 34 | 316.178 | 10 | 1.497 / 81.6 | element 17 |
| 35 | -272.344 | 23.737 | air |  |
| 36 | infinity | 116.5 | 1.5168 / 64.19 |  |
| 37 | infinity | 5 | air |  |
| 38 | infinity | 3 | 1.48749 / 70.44 |  |
| 39 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 122.692 | mm | 0.491 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.0613 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.255 deg | 20 | mm | 0.4 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, object
  distance.
- **Doubtful value** `bf` (calculated 0.203703): the file puts the object at infinity (focus 0.20);
  with the printed d0 = 45000 the table focuses at 0.54, near the printed 0.5.
