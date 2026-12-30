# Zoom lens, 17 elements, 81.6 to 392 mm, f/4.6 to 5.8

- lens: US8339712B2/example-1
- source: US8339712B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 81.6 to 392
- f_number: 4.6 to 5.8
- half_field_deg: 15 to 3.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus with the same, and method for manufacturing variable magnification optical system". It has
17 elements with spherical surfaces only. The focal length is 81.6 to 392 mm at f/4.6 to 5.8, with a
half field of 15 to 3.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d21 | d26 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 81.6 | 4.6 | 15 | 4.81 | 70.2 | 3.99 | 36.42 | 8.55 | 55.56 |
| 2 | 200 | 5.4 | 6 | 34.24 | 31.01 | 13.75 | 20.56 | 9.74 | 70.22 |
| 3 | 392 | 5.8 | 3.05 | 49.46 | 2 | 27.54 | 15.83 | 2 | 82.69 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 179.636 | 2.5 | 1.834 / 37.2 | element 1 |
| 2 | 74.9086 | 10 | 1.49782 / 82.6 | element 2 |
| 3 | -1035.68 | 0.2 | air |  |
| 4 | 79.3505 | 9 | 1.49782 / 82.6 | element 3 |
| 5 | -556.1685 | d5 | air |  |
| 6 | 133.4658 | 4.8 | 1.78472 / 25.7 | element 4 |
| 7 | -77.0017 | 1.8 | 1.8044 / 39.6 | element 5 |
| 8 | 123.6346 | 4 | air |  |
| 9 | -175.3368 | 1.7 | 1.64 / 60.1 | element 6 |
| 10 | 37.3811 | 3.5 | 1.72825 / 28.5 | element 7 |
| 11 | 60.8225 | 5.2 | air |  |
| 12 | -91.0525 | 2 | 1.795 / 45.3 | element 8 |
| 13 | 433.3106 | d13 | air |  |
| 14 | 73.1265 | 5.5 | 1.5168 / 64.1 | element 9 |
| 15 | -83.8137 | 0.2 | air |  |
| 16 | 61.0089 | 6 | 1.5168 / 64.1 | element 10 |
| 17 | -145.1031 | 2 | 1.80518 / 25.4 | element 11 |
| 18 | 209.2002 | d18 | air |  |
| 19 | -72.8028 | 2 | 1.48749 / 70.5 | element 12 |
| 20 | -154.907 | 2 | air |  |
| 21 | infinity | d21 | air | stop |
| 22 | 121.3551 | 4 | 1.48749 / 70.5 | element 13 |
| 23 | -103.9676 | 0.1 | air |  |
| 24 | 48.3824 | 6 | 1.48749 / 70.5 | element 14 |
| 25 | -47.3576 | 1.2 | 1.834 / 37.2 | element 15 |
| 26 | -522.9009 | d26 | air |  |
| 27 | 1784.6923 | 3.7 | 1.80518 / 25.4 | element 16 |
| 28 | -30.0632 | 1.1 | 1.795 / 45.3 | element 17 |
| 29 | 39.3186 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 81.6 | mm | 0.326 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 55.56 | mm | 0.222 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 70.22 | mm | 0.281 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 392 | mm | 1.57 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 82.69 | mm | 0.331 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses, distance to the image.
- Zoom lens with wide-angle, intermediate and telephoto positions, focused at infinity.
