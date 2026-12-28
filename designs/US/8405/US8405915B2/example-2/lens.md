# Camera lens, 21 elements, 81.6 mm, f/4.6

- lens: US8405915B2/example-2
- source: US8405915B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 81.6
- f_number: 4.6
- half_field_deg: 14.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zooming optical system, optical apparatus and
zooming optical system manufacturing method". It has 21 elements with spherical surfaces only. The
focal length is 81.6 mm at f/4.6, with a half field of 14.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 28.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 176.1767 | 3.1 | 1.79952 / 42.3 | element 1 |
| 2 | 83.701 | 8.5 | 1.49782 / 82.6 | element 2 |
| 3 | -8152.7306 | 0.1 | air |  |
| 4 | 90.6185 | 7.8 | 1.49782 / 82.6 | element 3 |
| 5 | 28397.549 | 15.0817 | air |  |
| 6 | 92.6435 | 2.8 | 1.84666 / 23.8 | element 4 |
| 7 | 69.3835 | 9.5 | 1.58913 / 61.2 | element 5 |
| 8 | 274.24 | 2 | air |  |
| 9 | 185.3195 | 1.9 | 1.816 / 46.6 | element 6 |
| 10 | 40.1404 | 4.6 | air |  |
| 11 | -102.8423 | 1.9 | 1.755 / 52.3 | element 7 |
| 12 | 40.3224 | 6.1 | 1.80809 / 22.8 | element 8 |
| 13 | -266.3547 | 2.3 | air |  |
| 14 | -61.0923 | 1.9 | 1.816 / 46.6 | element 9 |
| 15 | 554.0525 | 50.1722 | air |  |
| 16 | 585.3312 | 4.2 | 1.6968 / 55.5 | element 10 |
| 17 | -80.8093 | 0.2 | air |  |
| 18 | 55.237 | 7.4 | 1.603 / 65.5 | element 11 |
| 19 | -84.0213 | 2.3 | 1.84666 / 23.8 | element 12 |
| 20 | -1893.0691 | 0.1 | air |  |
| 21 | 60.6406 | 2.9 | 1.58913 / 61.2 | element 13 |
| 22 | 147.6093 | 2 | air |  |
| 23 | 81.2576 | 2.5 | 1.7552 / 27.5 | element 14 |
| 24 | 46.0346 | 3.3 | air |  |
| 25 | -103.3563 | 2.3 | 1.744 / 44.8 | element 15 |
| 26 | 42.0032 | 2.9 | 1.84666 / 23.8 | element 16 |
| 27 | 245.2611 | 4.1 | air |  |
| 28 | infinity | 22.6871 | air | stop |
| 29 | 37.4902 | 3.4 | 1.48749 / 70.5 | element 17 |
| 30 | 128.4907 | 12.2 | air |  |
| 31 | 62.3471 | 1.6 | 1.7552 / 27.5 | element 18 |
| 32 | 23.3504 | 5.8 | 1.48749 / 70.5 | element 19 |
| 33 | -62.7817 | 10.9546 | air |  |
| 34 | -32.6512 | 1.4 | 1.795 / 45.3 | element 20 |
| 35 | 35.0907 | 5 | 1.7552 / 27.5 | element 21 |
| 36 | -70.7458 | 55.07608 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 81.6 | mm | 0.326 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 55 | mm | 0.22 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
