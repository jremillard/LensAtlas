# Camera lens, 22 elements, 10.3 mm, f/4.6

- lens: US8605362B2/example-4
- source: US8605362B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.3
- f_number: 4.6
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus and method
for manufacturing zoom lens system". It has 22 elements and 2 aspheric surfaces. The focal length is
10.3 mm at f/4.6, with a half field of 39.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.3091 | 2 | 1.79504 / 28.69 | element 1 |
| 2 | 41.801 | 10.4 | 1.49782 / 82.57 | element 2 |
| 3 | -1007.6756 | 0.1 | air |  |
| 4 | 37.6062 | 5.15 | 1.83481 / 42.73 | element 3 |
| 5 | 98.9884 | 1.822 | air |  |
| 6 | 99.245 | 0.15 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 94.6723 | 1.4 | 1.83481 / 42.73 | element 5 |
| 8 | 12.0783 | 6 | air |  |
| 9 | -32.796 | 1 | 1.83481 / 42.73 | element 6 |
| 10 | 46.9143 | 0.4 | air |  |
| 11 | 25.5606 | 3.8 | 1.84666 / 23.8 | element 7 |
| 12 | -54.218 | 1 | 1.816 / 46.59 | element 8 |
| 13 | 54.1534 | 30.318 | air |  |
| 14 | 34.7874 | 0.8 | 1.85026 / 32.35 | element 9 |
| 15 | 16.6502 | 2.6 | 1.618 / 63.34 | element 10 |
| 16 | -37.1204 | 1.2 | air |  |
| 17 | 48.7843 | 2.6 | 1.49782 / 82.57 | element 11 |
| 18 | -18.541 | 0.8 | 1.85026 / 32.35 | element 12 |
| 19 | -41.7038 | 0.3 | air |  |
| 20 | 47.8525 | 1.6 | 1.6968 / 55.52 | element 13 |
| 21 | -59.5425 | 0.5 | air |  |
| 22 | infinity | 2.557 | air | stop |
| 23 | -33.1327 | 0.8 | 1.816 / 46.59 | element 14 |
| 24 | 23.8736 | 0.7 | air |  |
| 25 | -23.1424 | 0.8 | 1.816 / 46.59 | element 15 |
| 26 | 16.9872 | 2 | 1.80809 / 22.74 | element 16 |
| 27 | -33.9829 | 17.341 | air |  |
| 28 | 49.4602 | 3.5 | 1.58913 / 61.18 | element 17 |
| 29 | -19.7954 | 0.1 | air | asphere |
| 30 | 23.4122 | 4.4 | 1.49782 / 82.57 | element 18 |
| 31 | -23.4006 | 1 | 1.95 / 29.37 | element 19 |
| 32 | -80.0819 | 0.3 | air |  |
| 33 | 85.4967 | 1 | 1.883 / 40.66 | element 20 |
| 34 | 14.9004 | 4 | 1.51742 / 52.2 | element 21 |
| 35 | -50.2458 | 1.45 | air |  |
| 36 | -30.394 | 1 | 2.00069 / 25.46 | element 22 |
| 37 | -82.9601 | 21.672203 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | 14.1751 | 4.64891E-06 | -1.26998E-08 | -3.35661E-10 | 2.59761E-12 | -8.5193E-15 | 1.0256E-17 |
| 29 | 0.2313 | 1.39795E-05 | 3.25121E-08 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 21.775 | mm | 0.0871 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.3 deg | 8 | mm | 0.16 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 21.6722). The patent means something else, or the number was misread.
