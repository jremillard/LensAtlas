# Zoom lens, 16 elements, 49.521 to 103.764 mm, f/2.5 to 2.55

- lens: US11513325B2/example-7
- source: US11513325B2
- example: Numerical Example 7, TABLE-US-00025 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 49.521 to 103.764
- f_number: 2.5 to 2.55
- half_field_deg: 19.46 to 9.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Projection lens
system and image projection device". It has 16 elements with spherical surfaces only. The focal
length is 49.521 to 103.764 mm at f/2.5 to 2.55, with a half field of 19.46 to 9.42 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 4000 from surface 1.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d29 | d33 | d39 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 49.5209 | 2.50418 | 19.4618 | 2 | 48.0327 | 49.4939 | 2 | 16.5 | 1.038173 |
| 2 | 71.7754 | 2.52428 | 13.5353 | 31.0606 | 25.858 | 33.4964 | 8.9573 | 18.6541 | 1.039412 |
| 3 | 103.7644 | 2.55044 | 9.4178 | 55.5593 | 6 | 16.7471 | 20.0494 | 19.6707 | 1.039141 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.6326 | 3.6 | 1.738 / 32.3 | element 1 |
| 2 | 82.6357 | 1.3742 | air |  |
| 3 | 82.1082 | 17.5478 | 1.48749 / 70.2 | element 2 |
| 4 | -492.9547 | d4 | air |  |
| 5 | 396.9835 | 3 | 1.4586 / 90.2 | element 3 |
| 6 | 52.7547 | 11.5223 | air |  |
| 7 | 498.5115 | 2.3 | 1.437 / 95.1 | element 4 |
| 8 | 48.6772 | 0.2 | air |  |
| 9 | 48.5913 | 8.098 | 1.83481 / 42.7 | element 5 |
| 10 | 97.6903 | d10 | air |  |
| 11 | -62.4128 | 2 | 1.5168 / 64.2 | element 6 |
| 12 | 155.6954 | d12 | air |  |
| 13 | infinity | 14.2712 | air | stop in the patent, stop |
| 14 | 226.4709 | 5.5508 | 1.497 / 81.6 | element 7 |
| 15 | -94.7077 | 2.7195 | air |  |
| 16 | -49.7582 | 2 | 1.5168 / 64.2 | element 8 |
| 17 | -489.2303 | 16.1082 | air |  |
| 18 | 1212.4195 | 8.5629 | 1.55032 / 75.5 | element 9 |
| 19 | -61.9093 | 0.2 | air |  |
| 20 | 99.1213 | 6.0239 | 1.5927 / 35.4 | element 10 |
| 21 | -448.6253 | 10.5121 | air |  |
| 22 | -129.1976 | 2 | 1.673 / 38.3 | element 11 |
| 23 | 88.9848 | 2.0188 | air |  |
| 24 | 156.0379 | 7.4572 | 1.437 / 95.1 | element 12 |
| 25 | -92.956 | 2.9371 | air |  |
| 26 | -56.6136 | 2.2 | 1.673 / 38.3 | element 13 |
| 27 | -75.3718 | 29.7959 | air |  |
| 28 | 139.3874 | 10.3901 | 1.437 / 95.1 | element 14 |
| 29 | -107.3796 | d29 | air |  |
| 30 | 72.0006 | 2.2 | 1.738 / 32.3 | element 15 |
| 31 | 52.1777 | 3.4523 | air |  |
| 32 | 79.8399 | 5.931 | 1.437 / 95.1 | element 16 |
| 33 | 485.7718 | d33 | air |  |
| 34 | infinity | 91 | 1.5168 / 64.2 |  |
| 35 | infinity | 1 | air |  |
| 36 | infinity | 1 | 1.47401 / 65.4 |  |
| 37 | infinity | 1 | air |  |
| 38 | infinity | 3 | 1.50847 / 61.2 |  |
| 39 | infinity | d39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 49.5209 | mm | 0.198 | printed | TABLE-US-00025 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.03636 | mm | 0.0248 | printed | TABLE-US-00025 or the text next to it |
| f_2 | focal length | position 2 | 71.7754 | mm | 0.287 | printed | TABLE-US-00025 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.03736 | mm | 0.0359 | printed | TABLE-US-00025 or the text next to it |
| f_3 | focal length | position 3 | 103.7644 | mm | 0.415 | printed | TABLE-US-00025 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.03674 | mm | 0.0519 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
- **Doubtful values** `bf_1` (calculated 0.442257), `bf_2` (calculated -0.200836), `bf_3`
  (calculated -1.54098): object is at about 4000 mm, not infinity.
