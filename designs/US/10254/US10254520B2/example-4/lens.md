# Camera lens, 18 elements, 79.99 mm, f/4.53

- lens: US10254520B2/example-4
- source: US10254520B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 79.99
- f_number: 4.53
- half_field_deg: 14.99
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Variable power optical system, optical device,
and manufacturing method for variable power optical system". It has 18 elements with spherical
surfaces only. The focal length is 79.99 mm at f/4.53, with a half field of 14.99 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.99 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.047 | 1.809 | 1.84666 / 23.8 | element 1 |
| 2 | 51.276 | 0.197 | air |  |
| 3 | 52.188 | 7.381 | 1.49782 / 82.57 | element 2 |
| 4 | 256.459 | 0.1 | air |  |
| 5 | 105.571 | 5.077 | 1.48749 / 70.31 | element 3 |
| 6 | -828.866 | 2 | air |  |
| 7 | 86.6 | 1 | 1.6968 / 55.52 | element 4 |
| 8 | 29.932 | 9.019 | air |  |
| 9 | -51.861 | 1 | 1.456 / 91.36 | element 5 |
| 10 | 104.632 | 15.308 | air |  |
| 11 | 46.766 | 4.902 | 1.84666 / 23.8 | element 6 |
| 12 | -113.685 | 5.507 | air |  |
| 13 | -70.862 | 7.42 | 1.456 / 91.36 | element 7 |
| 14 | -52.828 | 1 | 1.79504 / 28.69 | element 8 |
| 15 | 329.341 | 2.504 | air |  |
| 16 | -34.709 | 1 | 1.902 / 25.26 | element 9 |
| 17 | -86.976 | 11.236 | air |  |
| 18 | infinity | 1 | air | stop |
| 19 | 137.08 | 4.554 | 1.49782 / 82.57 | element 10 |
| 20 | -47.877 | 1.999 | air |  |
| 21 | 67.075 | 3.927 | 1.95 / 29.37 | element 11 |
| 22 | 27.764 | 6.518 | 1.6393 / 44.83 | element 12 |
| 23 | -137.693 | 24.332 | air |  |
| 24 | -35.058 | 1 | 1.68893 / 31.16 | element 13 |
| 25 | -79.902 | 0.1 | air |  |
| 26 | 54.365 | 4.553 | 1.49782 / 82.57 | element 14 |
| 27 | -247.547 | 8.1 | air |  |
| 28 | -106.325 | 2.409 | 1.90265 / 35.72 | element 15 |
| 29 | -58.138 | 17.732 | air |  |
| 30 | 97.294 | 2 | 1.85026 / 32.35 | element 16 |
| 31 | 18.103 | 8.42 | 1.78472 / 25.64 | element 17 |
| 32 | 1118.256 | 3.259 | air |  |
| 33 | -34.479 | 2 | 1.90366 / 31.27 | element 18 |
| 34 | -96.844 | 39.016876 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 79.99 | mm | 0.32 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 39 | mm | 0.156 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.99 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
