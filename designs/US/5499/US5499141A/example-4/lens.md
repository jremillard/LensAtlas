# Zoom lens, 11 elements, 39 to 111.1 mm, f/3.7 to 8

- lens: US5499141A/example-4
- source: US5499141A
- example: Example 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 111.1
- f_number: 3.7 to 8
- half_field_deg: 29.6 to 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 11 elements with spherical
surfaces only. The focal length is 39 to 111.1 mm at f/3.7 to 8, with a half field of 29.6 to 10.8
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d9 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 39 | 3.7 | 29.6 | 2.5219 | 1.8931 | 6.695 | 13.1072 | 9.652973 |
| 2 | 63.1 | 5.2 | 18.5 | 8.6014 | 3.8862 | 4.7019 | 7.0277 | 25.410716 |
| 3 | 111.1 | 8 | 10.8 | 13.736 | 6.4678 | 2.1203 | 1.8931 | 54.654492 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.5278 | 1.641 | 1.80518 / 25.35 | element 1 |
| 2 | 34.7806 | 0.631 | air |  |
| 3 | 30.7151 | 3.147 | 1.6228 / 57.03 | element 2 |
| 4 | -228.7947 | d4 | air |  |
| 5 | -29.4103 | 1.262 | 1.67025 / 57.53 | element 3 |
| 6 | -64.0262 | d6 | air |  |
| 7 | -36.7238 | 1.262 | 1.77279 / 49.45 | element 4 |
| 8 | 29.1277 | 2.406 | 1.7552 / 27.61 | element 5 |
| 9 | -105.3165 | d9 | air |  |
| 10 | infinity | 1.893 | air | stop |
| 11 | 66.1851 | 2.064 | 1.62041 / 60.14 | element 6 |
| 12 | -51.0312 | 0.126 | air |  |
| 13 | 55.6168 | 3.433 | 1.5186 / 69.98 | element 7 |
| 14 | -12.1334 | 2.639 | 1.80518 / 25.35 | element 8 |
| 15 | -21.3151 | d15 | air |  |
| 16 | -38.1622 | 2.671 | 1.7552 / 27.61 | element 9 |
| 17 | -19.778 | 1.79 | air |  |
| 18 | -26.2643 | 1.515 | 1.7481 / 52.3 | element 10 |
| 19 | -66.0439 | 3.752 | air |  |
| 20 | -15.2834 | 1.515 | 1.713 / 53.93 | element 11 |
| 21 | -231.6359 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.6548 | mm | 0.0386 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 63.1 | mm | 0.252 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.4148 | mm | 0.102 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 111.1 | mm | 0.444 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 54.665 | mm | 0.219 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
