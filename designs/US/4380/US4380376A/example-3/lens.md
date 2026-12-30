# Zoom lens, 13 elements, 36 to 103 mm, f/3.5

- lens: US4380376A/example-3
- source: US4380376A
- example: Example 3 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 103
- f_number: 3.5
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom objective". It has 13 elements with
spherical surfaces only. The focal length is 36 to 103 mm at f/3.5, with a half field of 30 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | d6 | d13 | d24 | half field (deg) |
|---|---|---|---|---|---|
| 1 | 36 | 0.15 | 32.612 | 50.804 | 30 |
| 2 | 61 | 15.15 | 16.095 | 56.322 | not given |
| 3 | 103 | 33.15 | 0.885 | 48.531 | not given |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 328.38416 | 2.5 | 1.80518 / 25.4 | element 1 |
| 2 | 81.8017 | 0.82 | air |  |
| 3 | 95.53598 | 8.02 | 1.62041 / 60.3 | element 2 |
| 4 | -183.65376 | 0.15 | air |  |
| 5 | 51.85476 | 4.83 | 1.6516 / 58.6 | element 3 |
| 6 | 203.13189 | d6 | air |  |
| 7 | 596.67526 | 1 | 1.7859 / 44.2 | element 4 |
| 8 | 31.43494 | 3.03 | air |  |
| 9 | 198.67344 | 2.16 | 1.80518 / 25.4 | element 5 |
| 10 | -84.98376 | 0.7 | 1.7859 / 44.2 | element 6 |
| 11 | 22.19917 | 2.41 | air |  |
| 12 | 25.11164 | 2.46 | 1.80518 / 25.4 | element 7 |
| 13 | 63.75892 | d13 | air |  |
| 14 | 40.94271 | 4.05 | 1.62041 / 60.3 | element 8 |
| 15 | -480.44814 | 0.15 | air |  |
| 16 | 35.60846 | 4.43 | 1.62041 / 60.3 | element 9 |
| 17 | -213.79195 | 5.69 | air |  |
| 18 | -39.29927 | 4.09 | 1.6668 / 33 | element 10 |
| 19 | 26.19201 | 3.91 | air |  |
| 20 | 1213.80872 | 3.41 | 1.62299 / 58.2 | element 11 |
| 21 | -45.00678 | 1.17 | air |  |
| 22 | -94.99096 | 1.2 | 1.60342 / 38 | element 12 |
| 23 | 36.59736 | 5.78 | 1.6968 / 55.5 | element 13 |
| 24 | -37.05299 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 50.804 | mm | 0.216 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 61 | mm | 0.244 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 56.322 | mm | 0.366 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 103 | mm | 0.412 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 48.531 | mm | 0.618 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text gives a full angle of at least 60 degrees at the shortest focal length for the
  lenses of this invention.
- One misprint of the patent text is corrected here: the radius of surface 17 is -213.79195, the
  patent text has -231.79195. With this number the printed back focus follows at all three
  positions.
- The calculated focal length at position 2 is 0.44 % away from the printed one, which has no
  decimals.
- The table was read by an AI from the text of the patent and traced before it was taken.
