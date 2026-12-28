# Camera lens, 21 elements, 81.6 mm, f/4.6

- lens: US8405915B2/example-5
- source: US8405915B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 81.6
- f_number: 4.6
- half_field_deg: 14.85
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zooming optical system, optical apparatus and
zooming optical system manufacturing method". It has 21 elements with spherical surfaces only. The
focal length is 81.6 mm at f/4.6, with a half field of 14.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 27.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 179.4338 | 2.5 | 1.8061 / 40.9 | element 1 |
| 2 | 89.5051 | 10 | 1.49782 / 82.5 | element 2 |
| 3 | -446.64 | 0.1 | air |  |
| 4 | 110.9379 | 5.5 | 1.49782 / 82.5 | element 3 |
| 5 | 234.3333 | 14.531 | air |  |
| 6 | 92.309 | 3.3 | 1.78472 / 25.7 | element 4 |
| 7 | 70.7791 | 8.4 | 1.48749 / 70.5 | element 5 |
| 8 | -25475.849 | 2.0014 | air |  |
| 9 | 1009.0937 | 4.8 | 1.80518 / 25.4 | element 6 |
| 10 | -89.8865 | 1.8 | 1.7725 / 49.6 | element 7 |
| 11 | 65.0749 | 4 | air |  |
| 12 | -181.3777 | 1.7 | 1.7725 / 49.6 | element 8 |
| 13 | 36.8152 | 6 | 1.78472 / 25.7 | element 9 |
| 14 | 226.5434 | 4.2 | air |  |
| 15 | -66.7353 | 2 | 1.62299 / 58.2 | element 10 |
| 16 | 368.8553 | 54.2333 | air |  |
| 17 | 66.6763 | 5 | 1.56384 / 60.7 | element 11 |
| 18 | -110.2881 | 0.1 | air |  |
| 19 | 44.79 | 6.2 | 1.48749 / 70.5 | element 12 |
| 20 | -80.0154 | 2 | 1.7552 / 27.5 | element 13 |
| 21 | 132.4317 | 0.1 | air |  |
| 22 | 115.9136 | 5 | 1.48749 / 70.5 | element 14 |
| 23 | -100.6044 | 2.8656 | air |  |
| 24 | -47.5857 | 4 | 1.80809 / 22.8 | element 15 |
| 25 | -36.6835 | 1.8 | 1.72916 / 54.7 | element 16 |
| 26 | 173.4251 | 2.3 | air |  |
| 27 | infinity | 10.0853 | air | stop |
| 28 | 470.5912 | 4 | 1.48749 / 70.5 | element 17 |
| 29 | -41.7072 | 0.1 | air |  |
| 30 | 51.3411 | 1.2 | 1.801 / 35 | element 18 |
| 31 | 34.1887 | 5 | 1.48749 / 70.5 | element 19 |
| 32 | -432.2669 | 20.4765 | air |  |
| 33 | -31.9511 | 1.1 | 1.788 / 47.4 | element 20 |
| 34 | 32.823 | 4.5 | 1.6727 / 32.1 | element 21 |
| 35 | -81.3002 | 55.724328 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 81.6 | mm | 0.326 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 55.7244 | mm | 0.223 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
