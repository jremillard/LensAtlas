# Telephoto lens, 15 elements, 117.856 mm, f/2.91

- lens: US10620398B2/example-4
- source: US10620398B2
- example: Example 4, TABLE-US-00007 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 117.856
- f_number: 2.91
- half_field_deg: 6.6
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens having a high maximum imaging
magnification and a small F number and imaging apparatus". It has 15 elements with spherical
surfaces only. The focal length is 117.856 mm at f/2.91, with a half field of 6.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 385.00082 | 3.182 | 1.48749 / 70.24 | element 1 |
| 2 | -388.34694 | 0.3 | air |  |
| 3 | 236.78623 | 4.424 | 1.43875 / 94.66 | element 2 |
| 4 | -183.24682 | 0.1 | air |  |
| 5 | 114.33147 | 3.916 | 1.43875 / 94.66 | element 3 |
| 6 | 3046.45858 | 0.1 | air |  |
| 7 | 79.48954 | 6.51 | 1.65412 / 39.68 | element 4 |
| 8 | -138.02026 | 1.4 | 1.7725 / 49.6 | element 5 |
| 9 | 179.44322 | 4.446 | air |  |
| 10 | -256.3747 | 1.2 | 1.5168 / 64.2 | element 6 |
| 11 | 51.24453 | 52.036 | air |  |
| 12 | 44.61272 | 3.514 | 1.43875 / 94.66 | element 7 |
| 13 | -176.19612 | 0.1 | air |  |
| 14 | 49.0253 | 1.01 | 1.76182 / 26.52 | element 8 |
| 15 | 24.09456 | 4.4 | 1.497 / 81.54 | element 9 |
| 16 | -3484.89243 | 2 | air |  |
| 17 | infinity | 2 | air | stop |
| 18 | -83.72966 | 1 | 1.85478 / 24.8 | element 10 |
| 19 | 32.40225 | 0.684 | air |  |
| 20 | 49.41898 | 3.4 | 1.883 / 40.76 | element 11 |
| 21 | -77.01013 | 1.8 | air |  |
| 22 | -1228.80819 | 0.91 | 1.673 / 38.15 | element 12 |
| 23 | 15.625 | 3.46 | 2.00069 / 25.46 | element 13 |
| 24 | 22.88396 | 3.5 | air |  |
| 25 | -70.17669 | 1.5 | 1.62041 / 60.29 | element 14 |
| 26 | 167.16281 | 4.439 | air |  |
| 27 | 94.9581 | 5.615 | 1.85478 / 24.8 | element 15 |
| 28 | -44.35792 | 42.193 | air |  |
| 29 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 30 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 117.856 | mm | 0.471 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
