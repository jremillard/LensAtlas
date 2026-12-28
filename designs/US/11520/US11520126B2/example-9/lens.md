# Zoom lens, 19 elements, 87.426 to 165.27 mm, f/2.49 to 2.5

- lens: US11520126B2/example-9
- source: US11520126B2
- example: Numerical Example 9, TABLE-US-00035 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 87.426 to 165.27
- f_number: 2.49 to 2.5
- half_field_deg: 11.36 to 5.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Projection lens
system and image projection device". It has 19 elements with spherical surfaces only. The focal
length is 87.426 to 165.27 mm at f/2.49 to 2.5, with a half field of 11.36 to 5.99 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d18 | d39 | d45 |
|---|---|---|---|---|---|---|---|
| 1 | 87.4258 | 2.48584 | 11.3587 | 2 | 48.3953 | 16.5091 | 0.411965 |
| 2 | 120.1787 | 2.49939 | 8.2567 | 21.1127 | 22.9172 | 22.8744 | -0.149209 |
| 3 | 165.2702 | 2.50123 | 5.9944 | 41.285 | 2 | 23.6194 | -1.196829 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 162.1425 | 10.0234 | 1.497 / 81.6 | element 1 |
| 2 | -263.0639 | 0.2 | air |  |
| 3 | 302.1001 | 3.7377 | 1.72916 / 54.7 | element 2 |
| 4 | 975.4174 | 3.3406 | air |  |
| 5 | -326.7942 | 3 | 1.5927 / 35.4 | element 3 |
| 6 | 86.8398 | 0.8486 | air |  |
| 7 | 89.786 | 7.4898 | 1.8042 / 46.5 | element 4 |
| 8 | 386.6735 | d8 | air |  |
| 9 | 133.7793 | 4.9217 | 1.738 / 32.3 | element 5 |
| 10 | 7926.0056 | 8.2588 | air |  |
| 11 | 267.7651 | 2 | 1.5168 / 64.2 | element 6 |
| 12 | 73.7733 | 4.4115 | air |  |
| 13 | -154.9122 | 2 | 1.5168 / 64.2 | element 7 |
| 14 | 51.8333 | 6.4582 | air |  |
| 15 | -68.8048 | 2 | 1.5168 / 64.2 | element 8 |
| 16 | 308.0358 | 9.8438 | air |  |
| 17 | 136.4113 | 3.9202 | 1.5927 / 35.4 | element 9 |
| 18 | infinity | d18 | air |  |
| 19 | infinity | 17.5425 | air | stop in the patent, stop |
| 20 | 185.0889 | 7.4513 | 1.497 / 81.6 | element 10 |
| 21 | -94.3087 | 1.7236 | air |  |
| 22 | -69.9549 | 2.2 | 1.673 / 38.3 | element 11 |
| 23 | -142.0263 | 4.3518 | air |  |
| 24 | 81.8745 | 7.408 | 1.5927 / 35.4 | element 12 |
| 25 | -469.3507 | 6.5141 | air |  |
| 26 | -203.2278 | 2.2 | 1.673 / 38.3 | element 13 |
| 27 | 86.7912 | 0.9116 | air |  |
| 28 | 98.1618 | 9.7425 | 1.4586 / 90.2 | element 14 |
| 29 | -87.2016 | 32.7003 | air |  |
| 30 | 55.1161 | 2.2 | 1.738 / 32.3 | element 15 |
| 31 | 50.439 | 13.2363 | air |  |
| 32 | -50.2682 | 2.2 | 1.58144 / 40.7 | element 16 |
| 33 | 160.3233 | 3.4755 | air |  |
| 34 | -512.4664 | 5.0397 | 1.738 / 32.3 | element 17 |
| 35 | -109.0424 | 0.2 | air |  |
| 36 | 165.0072 | 9.7815 | 1.4586 / 90.2 | element 18 |
| 37 | -92.3468 | 0.2 | air |  |
| 38 | 90.2342 | 8.5335 | 1.4586 / 90.2 | element 19 |
| 39 | -483.456 | d39 | air |  |
| 40 | infinity | 91 | 1.5168 / 64.2 |  |
| 41 | infinity | 1 | air |  |
| 42 | infinity | 1 | 1.47401 / 65.4 |  |
| 43 | infinity | 1 | air |  |
| 44 | infinity | 3 | 1.50847 / 61.2 |  |
| 45 | infinity | d45 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 87.4258 | mm | 0.35 | printed | TABLE-US-00035 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.02659 | mm | 0.0437 | printed | TABLE-US-00035 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.3587 deg, position 1 | 17.35 | mm | 0.347 | printed | TABLE-US-00035 or the text next to it |
| f_2 | focal length | position 2 | 120.1787 | mm | 0.481 | printed | TABLE-US-00035 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.01686 | mm | 0.0601 | printed | TABLE-US-00035 or the text next to it |
| f_3 | focal length | position 3 | 165.2702 | mm | 0.661 | printed | TABLE-US-00035 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.01656 | mm | 0.0826 | printed | TABLE-US-00035 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent. Something stays unclear, see below.
- The printed BF of about 1.02 and the zoom spacings belong to a finite projection distance that the
  patent does not state (about 12 m would fit); the table prints OBJECT PLANE ∞.
- **Doubtful value** `bf_1` (calculated 0.411965): printed 1.02659 is for an unstated finite object
  distance.
- **Doubtful value** `bf_2` (calculated -0.149209): printed 1.01686 is for an unstated finite object
  distance.
- **Doubtful value** `bf_3` (calculated -1.19683): printed 1.01656 is for an unstated finite object
  distance.
