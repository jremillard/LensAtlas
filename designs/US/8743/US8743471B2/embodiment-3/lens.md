# Zoom lens, 9 elements, 14.49 to 40.53 mm, f/3.64 to 5.82

- lens: US8743471B2/embodiment-3
- source: US8743471B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.49 to 40.53
- f_number: 3.64 to 5.82
- half_field_deg: 40.03 to 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 9 elements and 8 aspheric surfaces. The focal length is 14.49
to 40.53 mm at f/3.64 to 5.82, with a half field of 40.03 to 14.7 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 14.49 | 3.64035 | 40.0343 | 19.8657 | 2.0487 | 6.0271 | 14.198341 |
| 2 | 24.2339 | 5.61714 | 24.2556 | 7.8824 | 6.2078 | 7.4275 | 14.198098 |
| 3 | 40.5303 | 5.82436 | 14.6951 | 0.6 | 12.9237 | 9.2073 | 14.197318 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.6051 | 0.75 | 1.91082 / 35.2 | element 1 |
| 2 | 9.6404 | 5.4081 | air |  |
| 3 | -20.7912 | 0.45 | 1.587 / 59.6 | element 2, asphere |
| 4 | -1000 | 0.2 | air | asphere |
| 5 | 31.431 | 1.3814 | 1.94595 / 18 | element 3 |
| 6 | 114.8367 | d6 | air |  |
| 7 | 12.261 | 2.0848 | 1.772 / 50 | element 4, asphere |
| 8 | -169.2236 | 1 | air | asphere |
| 9 | infinity | 2.1703 | air | stop |
| 10 | 42.5636 | 0.9343 | 1.8061 / 33.3 | element 5 |
| 11 | 7.0569 | 2.639 | 1.497 / 81.6 | element 6 |
| 12 | -26.912 | 1.5 | air |  |
| 13 | 44.0987 | 1.248 | 1.53172 / 48.8 | element 7 |
| 14 | -221.4626 | d14 | air |  |
| 15 | -176.4589 | 0.3 | 1.81 / 41 | element 8, asphere |
| 16 | 13.2475 | d16 | air | asphere |
| 17 | 46.5678 | 3.3626 | 1.81 / 41 | element 9, asphere |
| 18 | -48.0834 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 7.78291E-05 | -3.38646E-06 | 4.55802E-08 | -3.51518E-10 |
| 4 | 0 | 3.22844E-05 | -3.38302E-06 | 4.32082E-08 | -3.04902E-10 |
| 7 | 0 | -3.90952E-05 | 1.24439E-06 | -5.28256E-08 | 7.33511E-10 |
| 8 | 0 | 4.15736E-05 | 1.04515E-06 | -5.13579E-08 | 7.66552E-10 |
| 15 | 0 | 1E-04 | -6.78629E-06 | 1.21372E-07 | 1.39852E-10 |
| 16 | 0 | 1.23134E-04 | -6.69164E-06 | 9.18276E-08 | 1.44103E-10 |
| 17 | 0 | -2.10511E-05 | 4.47712E-07 | -8.11996E-10 | -3.09462E-11 |
| 18 | 0 | -3.28057E-05 | 1.25071E-07 | 4.40036E-09 | -5.42982E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.49 | mm | 0.058 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.199 | mm | 0.0568 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.0343 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 24.2339 | mm | 0.0969 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.199 | mm | 0.0568 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 40.5303 | mm | 0.162 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.199 | mm | 0.0568 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
