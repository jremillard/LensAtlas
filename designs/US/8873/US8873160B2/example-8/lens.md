# Telephoto lens, 13 elements, 69.07 mm, f/2.96

- lens: US8873160B2/example-8
- source: US8873160B2
- example: Example 8, TABLE-US-00013 in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 69.07
- f_number: 2.96
- half_field_deg: 8.97
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Imaging Corp. from the patent "Taking lens system and image pickup
apparatus using the same". It has 13 elements with spherical surfaces only. The focal length is
69.07 mm at f/2.96, with a half field of 8.97 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.97 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 170.733 | 4.5 | 1.67906 / 56.56 | element 1 |
| 2 | -62.309 | 0.1 | air |  |
| 3 | 55.992 | 3.59 | 1.66652 / 57.09 | element 2 |
| 4 | -408.165 | 1.3 | air |  |
| 5 | -63.993 | 1.6 | 1.84666 / 23.78 | element 3 |
| 6 | 230.919 | 0.1 | air |  |
| 7 | 36.352 | 4.06 | 1.48988 / 69.97 | element 4 |
| 8 | -129.94 | 4.85 | air |  |
| 9 | -176.369 | 1.2 | 1.71614 / 55.14 | element 5 |
| 10 | 21.573 | 3.02 | air |  |
| 11 | -24.019 | 1.2 | 1.67309 / 37.73 | element 6 |
| 12 | 33.646 | 3.07 | 1.83539 / 24.07 | element 7 |
| 13 | -41.833 | 15.66 | air |  |
| 14 | infinity | 8 | air | stop |
| 15 | 741.056 | 2.96 | 1.67772 / 56.62 | element 8 |
| 16 | -34.053 | 0.1 | air |  |
| 17 | 69.172 | 4 | 1.60197 / 60.4 | element 9 |
| 18 | -21.967 | 1.2 | 1.84666 / 23.78 | element 10 |
| 19 | -60.245 | 0.1 | air |  |
| 20 | 78.301 | 1.2 | 1.729 / 54.7 | element 11 |
| 21 | 33.209 | 17.64 | air |  |
| 22 | -50.168 | 1.2 | 1.54095 / 64.77 | element 12 |
| 23 | 19.947 | 3.2 | 1.70647 / 43.25 | element 13 |
| 24 | 12954.948 | 16.74 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 69.07 | mm | 0.276 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 16.737 | mm | 0.0669 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 8.97 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
