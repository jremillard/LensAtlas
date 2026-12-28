# Camera lens, 21 elements, 81.6 mm, f/4.6

- lens: US8405915B2/example-12
- source: US8405915B2
- example: Example 12, TABLE-US-00012 in text.md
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
| 1 | 125.5034 | 3.1 | 1.79952 / 42.3 | element 1 |
| 2 | 76.9564 | 8.2 | 1.49782 / 82.6 | element 2 |
| 3 | 597.3071 | 0.1 | air |  |
| 4 | 92.8195 | 7.5 | 1.49782 / 82.6 | element 3 |
| 5 | 5664.2677 | 14.2414 | air |  |
| 6 | 83.4732 | 2.8 | 1.84666 / 23.8 | element 4 |
| 7 | 61.8777 | 7.5 | 1.58913 / 61.2 | element 5 |
| 8 | 222.6063 | 2.2446 | air |  |
| 9 | 218.694 | 1.9 | 1.816 / 46.6 | element 6 |
| 10 | 42.0813 | 4 | air |  |
| 11 | -188.5623 | 1.9 | 1.755 / 52.3 | element 7 |
| 12 | 33.7734 | 6.4 | 1.80809 / 22.8 | element 8 |
| 13 | 1721.3104 | 2.9 | air |  |
| 14 | -63.5455 | 1.9 | 1.816 / 46.6 | element 9 |
| 15 | 188.3593 | 47.8881 | air |  |
| 16 | 193.5184 | 5 | 1.6968 / 55.5 | element 10 |
| 17 | -79.5259 | 0.2 | air |  |
| 18 | 67.1328 | 7.3 | 1.603 / 65.5 | element 11 |
| 19 | -66.5546 | 2.3 | 1.84666 / 23.8 | element 12 |
| 20 | -315.3675 | 0.1 | air |  |
| 21 | 74.7539 | 2.9 | 1.58913 / 61.2 | element 13 |
| 22 | 129.8989 | 4.1814 | air |  |
| 23 | 312.5475 | 2.5 | 1.7552 / 27.5 | element 14 |
| 24 | 69.6022 | 3.3 | air |  |
| 25 | -86.8084 | 2.3 | 1.744 / 44.8 | element 15 |
| 26 | 39.3145 | 3.3 | 1.84666 / 23.8 | element 16 |
| 27 | -38124.251 | 4.1 | air |  |
| 28 | infinity | 28.3974 | air | stop |
| 29 | 25.1712 | 4.2 | 1.48749 / 70.5 | element 17 |
| 30 | 87.3944 | 5.4 | air |  |
| 31 | 66.9683 | 1.6 | 1.7552 / 27.5 | element 18 |
| 32 | 18.6535 | 6.7 | 1.48749 / 70.5 | element 19 |
| 33 | -69.4145 | 11.3 | air |  |
| 34 | -23.7461 | 1.4 | 1.795 / 45.3 | element 20 |
| 35 | 27.0073 | 6.1 | 1.7552 / 27.5 | element 21 |
| 36 | -40.9113 | 54.914014 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 81.6 | mm | 0.326 | printed | TABLE-US-00012 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 55.1067 | mm | 0.22 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
