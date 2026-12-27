# Zoom lens, 13 elements, 24.719 to 43.65 mm, f/2.91

- lens: US12248127B2/embodiment-6
- source: US12248127B2
- example: Embodiment 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.719 to 43.65
- f_number: 2.91
- half_field_deg: 1.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by TAMRON CO., LTD. from the patent "Zoom lens and image device". It has 13 elements and
4 aspheric surfaces. The focal length is 24.719 to 43.65 mm at f/2.91, with a half field of 1.38
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d9 | d15 | d17 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.719 | 2.91 | 1.38 | 23.476 | 10.685 | 2.206 | 6.022 | 1 |
| 2 | 33.901 | 2.91 | 1.38 | 11.524 | 5.546 | 2.063 | 6.164 | 9.013 |
| 3 | 43.65 | 2.91 | 1.38 | 4.479 | 1.845 | 2.156 | 6.072 | 16.557 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.558 | 1.6 | 1.6968 / 55.46 | element 1 |
| 2 | 23.562 | 8.7 | air |  |
| 3 | -824.263 | 1.2 | 1.497 / 81.61 | element 2 |
| 4 | 31.222 | 5.3 | air |  |
| 5 | 29.335 | 3 | 1.84666 / 23.78 | element 3 |
| 6 | 40.544 | d6 | air |  |
| 7 | 30.587 | 1 | 1.83481 / 42.72 | element 4 |
| 8 | 17.282 | 5.5 | 1.61997 / 63.88 | element 5 |
| 9 | 180.487 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 36.477 | 2.55 | 1.59349 / 67 | element 6, asphere |
| 12 | 188.34 | 0.26 | air | asphere |
| 13 | 33.044 | 1 | 1.60342 / 38.03 | element 7 |
| 14 | 17.124 | 8.1 | 1.497 / 81.61 | element 8 |
| 15 | -32.265 | d15 | air |  |
| 16 | 189.357 | 0.8 | 1.56883 / 56.04 | element 9 |
| 17 | 16.386 | d17 | air |  |
| 18 | 40.517 | 6.7 | 1.755 / 52.32 | element 10 |
| 19 | -21.706 | 0.28 | air |  |
| 20 | -24.479 | 1 | 1.54072 / 47.23 | element 11 |
| 21 | 25.518 | 4.9 | air |  |
| 22 | -73.79 | 1.8 | 1.80604 / 40.74 | element 12, asphere |
| 23 | -219.998 | d23 | air | asphere |
| 24 | 26891.8 | 3.2 | 1.72916 / 54.67 | element 13 |
| 25 | -92.223 | 12.5 | air |  |
| 26 | infinity | 2.5 | 1.5168 / 64.17 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 11 | 0 | -3.95079E-06 | -2.56387E-08 | -2.83126E-10 | -6.21002E-14 | -2.18663E-15 |
| 12 | 0 | 1.5775E-05 | -1.78106E-08 | -1.54441E-10 | -9.95994E-13 | 9.02354E-16 |
| 22 | 0 | -8.68425E-05 | 2.00621E-08 | 2.83431E-10 | -7.0624E-12 | 6.08187E-14 |
| 23 | 0 | -7.10563E-05 | 1.10831E-07 | -3.10811E-10 | 1.52486E-12 | 6.68018E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.719 | mm | 0.0989 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 1.38 deg, position 1 | 21.633 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 33.901 | mm | 0.136 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 43.65 | mm | 0.175 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih_1`
  (calculated 0.594112). The patent means something else, or the number was misread.
