# Telephoto lens, 17 elements, 294.001 mm, f/4.13

- lens: US9297984B2/example-5
- source: US9297984B2
- example: Example 5, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 294.001
- f_number: 4.13
- half_field_deg: 2.15
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Image forming lens system and image pickup
apparatus using the same". It has 17 elements with spherical surfaces only. The focal length is
294.001 mm at f/4.13, with a half field of 2.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5625.628 | 6.5 | 1.48749 / 70.23 | element 1 |
| 2 | -170.513 | 10.239 | air |  |
| 3 | 112.896 | 11.5 | 1.497 / 81.54 | element 2 |
| 4 | -142.063 | 0 | air |  |
| 5 | -142.063 | 2 | 1.83481 / 42.71 | element 3 |
| 6 | -4106.011 | 30.703 | air |  |
| 7 | 39.797 | 2 | 1.8 / 29.84 | element 4 |
| 8 | 30.739 | 13 | 1.43875 / 94.93 | element 5 |
| 9 | 3647.532 | 10.762 | air |  |
| 10 | infinity | 3.5 | air |  |
| 11 | 223.808 | 4.035 | 1.84666 / 23.78 | element 6 |
| 12 | -90.924 | 2 | 1.741 / 52.64 | element 7 |
| 13 | 54.535 | 4 | air |  |
| 14 | infinity | 2 | air |  |
| 15 | -207.922 | 1.5 | 1.7725 / 49.6 | element 8 |
| 16 | 93.506 | 3.26 | air |  |
| 17 | infinity | 2 | air | stop |
| 18 | -89.208 | 2.272 | 1.84666 / 23.78 | element 9 |
| 19 | -44.367 | 0.1 | air |  |
| 20 | -60.388 | 0.9 | 1.603 / 65.44 | element 10 |
| 21 | 45.487 | 5 | air |  |
| 22 | 95.019 | 5.514 | 1.59551 / 39.24 | element 11 |
| 23 | -28.041 | 0.271 | air |  |
| 24 | -27.918 | 1 | 1.84666 / 23.78 | element 12 |
| 25 | -78.889 | 4.503 | air |  |
| 26 | 64.045 | 4 | 1.497 / 81.54 | element 13 |
| 27 | -94.092 | 6 | air |  |
| 28 | 200.994 | 2.3 | 1.84666 / 23.78 | element 14 |
| 29 | -82.706 | 0.1 | air |  |
| 30 | -82.956 | 0.9 | 1.7725 / 49.6 | element 15 |
| 31 | 34.659 | 32.582 | air |  |
| 32 | 61.636 | 4.276 | 1.58267 / 46.42 | element 16 |
| 33 | -76.839 | 0.1 | air |  |
| 34 | -157.236 | 0.8 | 1.84666 / 23.78 | element 17 |
| 35 | 187.822 | 48.997253 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294.001 | mm | 1.18 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 48.975 | mm | 0.196 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.15 deg | 11.45 | mm | 0.229 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 11.0909): the printed height may be that of the image sensor,
  or a rounded field angle.
