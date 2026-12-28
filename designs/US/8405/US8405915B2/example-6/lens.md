# Camera lens, 20 elements, 81.6 mm, f/4.6

- lens: US8405915B2/example-6
- source: US8405915B2
- example: Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 81.6
- f_number: 4.6
- half_field_deg: 15.05
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zooming optical system, optical apparatus and
zooming optical system manufacturing method". It has 20 elements with spherical surfaces only. The
focal length is 81.6 mm at f/4.6, with a half field of 15.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.05 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 151.4355 | 2.5 | 1.804 / 46.6 | element 1 |
| 2 | 80.9045 | 10 | 1.49782 / 82.5 | element 2 |
| 3 | -660.7905 | 0.1 | air |  |
| 4 | 103.7009 | 5.5 | 1.49782 / 82.5 | element 3 |
| 5 | 177.6269 | 13.412 | air |  |
| 6 | 97.7191 | 3.3 | 1.84666 / 23.8 | element 4 |
| 7 | 70.3201 | 8.4 | 1.58913 / 61.2 | element 5 |
| 8 | 2650.6755 | 2 | air |  |
| 9 | 2332.5539 | 4.8 | 1.80809 / 22.8 | element 6 |
| 10 | -95.5599 | 1.8 | 1.8044 / 39.6 | element 7 |
| 11 | 66.949 | 4 | air |  |
| 12 | -266.6149 | 1.7 | 1.7725 / 49.6 | element 8 |
| 13 | 29.9961 | 7 | 1.78472 / 25.7 | element 9 |
| 14 | 356.009 | 4.2 | air |  |
| 15 | -70.4727 | 2 | 1.744 / 44.8 | element 10 |
| 16 | 286.5097 | 52.6489 | air |  |
| 17 | 47.3805 | 7.9 | 1.5168 / 64.1 | element 11 |
| 18 | -59.1743 | 0.2 | air |  |
| 19 | 56.3209 | 7.7 | 1.48749 / 70.5 | element 12 |
| 20 | -40.0873 | 2 | 1.80518 / 25.4 | element 13 |
| 21 | -168.1697 | 2 | air |  |
| 22 | infinity | 3 | air | stop |
| 23 | -46.934 | 4 | 1.84666 / 23.8 | element 14 |
| 24 | -29.2304 | 1.8 | 1.741 / 52.7 | element 15 |
| 25 | 200.3114 | 20.101 | air |  |
| 26 | 490.9425 | 4 | 1.48749 / 70.5 | element 16 |
| 27 | -67.955 | 0.1 | air |  |
| 28 | 60.1092 | 1.2 | 1.84666 / 23.8 | element 17 |
| 29 | 36.2041 | 6 | 1.48749 / 70.5 | element 18 |
| 30 | -53.9995 | 14.5969 | air |  |
| 31 | -31.7589 | 1.1 | 1.755 / 52.3 | element 19 |
| 32 | 46.0734 | 3.7 | 1.84666 / 23.8 | element 20 |
| 33 | -8940.2754 | 55.000017 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 81.6 | mm | 0.326 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 55 | mm | 0.22 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
