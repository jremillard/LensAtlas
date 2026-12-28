# Camera lens, 20 elements, 71.23 mm, f/4.25

- lens: US8441739B2/example-4
- source: US8441739B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 71.23
- f_number: 4.25
- half_field_deg: 17.16
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and
method of manufacturing zoom optical system". It has 20 elements with spherical surfaces only. The
focal length is 71.23 mm at f/4.25, with a half field of 17.16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.157 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.5853 | 2.5 | 1.83079 / 33.24 | element 1 |
| 2 | 61.8846 | 8.8 | 1.49782 / 82.52 | element 2 |
| 3 | -2502.4443 | 0.1 | air |  |
| 4 | 61.0485 | 8.5 | 1.49782 / 82.52 | element 3 |
| 5 | 3247.119 | 1.5 | air |  |
| 6 | 1271.6072 | 2 | 1.81226 / 39.72 | element 4 |
| 7 | 32.2961 | 6.622 | air |  |
| 8 | -72.5848 | 1.8 | 1.487588 / 70.5 | element 5 |
| 9 | 36.7994 | 5.0132 | 1.846586 / 23.78 | element 6 |
| 10 | -408.4276 | 2.4231 | air |  |
| 11 | -51.3707 | 1.8 | 1.729273 / 54.64 | element 7 |
| 12 | 460.3188 | 22.173 | air |  |
| 13 | 133.8896 | 3.2225 | 1.729405 / 54.63 | element 8 |
| 14 | -138.3727 | 0.1 | air |  |
| 15 | 123.336 | 2 | 1.834 / 37.16 | element 9 |
| 16 | 39.9361 | 5.9 | 1.603001 / 65.46 | element 10 |
| 17 | -99.243 | 13.158 | air |  |
| 18 | -50 | 2 | 1.755199 / 27.51 | element 11 |
| 19 | -69.2551 | 17.641 | air |  |
| 20 | infinity | 0.1 | air | stop |
| 21 | 53.4321 | 3.7929 | 1.716315 / 55.44 | element 12 |
| 22 | -237.0413 | 0.1 | air |  |
| 23 | 41.6389 | 4 | 1.49782 / 82.52 | element 13 |
| 24 | -6903.8689 | 2 | 1.849124 / 31.49 | element 14 |
| 25 | 44.4196 | 16.778 | air |  |
| 26 | infinity | 2 | air |  |
| 27 | 71.7392 | 3.4 | 1.80809 / 22.79 | element 15 |
| 28 | -105.2565 | 1.6 | 1.692515 / 55.47 | element 16 |
| 29 | 34.4941 | 2.6264 | air |  |
| 30 | -771.7031 | 1.6 | 1.840743 / 30.47 | element 17 |
| 31 | 64.2379 | 1.5 | air |  |
| 32 | infinity | 1.5 | air |  |
| 33 | 47.779 | 4.1209 | 1.51429 / 65.99 | element 18 |
| 34 | -96.182 | 0.1 | air |  |
| 35 | 62.0757 | 3.9 | 1.504175 / 66.58 | element 19 |
| 36 | -311.1825 | 4.4088 | air |  |
| 37 | -33.3826 | 1.9 | 1.800999 / 34.96 | element 20 |
| 38 | -53.0369 | 51.785283 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 71.23 | mm | 0.285 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 51.8 | mm | 0.207 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 17.157 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
