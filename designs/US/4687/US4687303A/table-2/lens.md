# Zoom lens, 14 elements, 1 to 5.7 mm, f/1.2 to 1.6

- lens: US4687303A/table-2
- source: US4687303A
- example: TABLE 2 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.7
- f_number: 1.2 to 1.6
- half_field_deg: 25.25 to 4.72
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 14 elements with
spherical surfaces only. The focal length is 1 to 5.7 mm at f/1.2 to 1.6, with a half field of 25.25
to 4.72 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d16 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.2 | 25.25 | 0.1413 | 1.4503 | 0.9106 | 0.374 | 0.8454839 |
| 2 | 1.94 | not given | not given | 1.3573 | 1.1726 | 0.5219 | 0.7627 | 0.8447186 |
| 3 | 5.7 | 1.6 | 4.72 | 2.5734 | 0.296 | 0.1332 | 1.1514 | 0.8399773 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.8 | 0.24 | 1.80518 / 25.4 | element 1 |
| 2 | 3.75 | 0.77 | 1.60311 / 60.7 | element 2 |
| 3 | -10.73 | 0.02 | air |  |
| 4 | 2.89 | 0.35 | 1.60311 / 60.7 | element 3 |
| 5 | 5.13 | d5 | air |  |
| 6 | 4.76 | 0.12 | 1.7725 / 49.6 | element 4 |
| 7 | 1.37 | 0.43 | air |  |
| 8 | -1.7 | 0.12 | 1.7725 / 49.6 | element 5 |
| 9 | 1.68 | 0.38 | 1.84666 / 23.9 | element 6 |
| 10 | 80.91 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 21.3 | 0.38 | 1.7725 / 49.6 | element 7 |
| 13 | -3.91 | 0.02 | air |  |
| 14 | 4.08 | 0.54 | 1.744 / 44.7 | element 8 |
| 15 | -2.26 | 0.12 | 1.84666 / 23.9 | element 9 |
| 16 | -7.56 | d16 | air |  |
| 17 | -1.75 | 0.12 | 1.7725 / 49.6 | element 10 |
| 18 | -5.72 | 0.56 | air |  |
| 19 | infinity | 0.41 | 1.72 / 50.2 | element 11 |
| 20 | -2.28 | 0.01 | air |  |
| 21 | -14.28 | 0.38 | 1.72 / 50.2 | element 12 |
| 22 | -3.68 | 0.01 | air |  |
| 23 | 3.29 | 0.41 | 1.51633 / 64.1 | element 13 |
| 24 | -1.69 | 0.12 | 1.84666 / 23.9 | element 14 |
| 25 | -13.75 | 0.24 | air |  |
| 26 | infinity | 0.65 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.008 | printed | TABLE 2 in text.md |
| f_2 | focal length | position 2 | 1.94 | mm | 0.008 | printed | TABLE 2 in text.md |
| f_3 | focal length | position 3 | 5.7 | mm | 0.008 | printed | TABLE 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a shortest focal length of 1.
- Radius R21 is printed as 14.28. It is taken as -14.28: with it the focal lengths are 0.995, 1.929
  and 5.701 (printed 1.00, 1.94 and 5.70) and the images are sharp; as printed they are 17 percent
  too short.
- The table was read by an AI from the text of the patent and traced before it was taken.
