# Zoom lens, 14 elements, 16.15 to 27.16 mm, f/2.91

- lens: US12782682B2/example-5
- source: US12782682B2
- example: Example 5, TABLE-US-00021 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.15 to 27.16
- f_number: 2.91
- half_field_deg: 51.92 to 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Group Corporation from the patent "Zoom lens and imaging apparatus". It has 14
elements and 7 aspheric surfaces. The focal length is 16.15 to 27.16 mm at f/2.91, with a half field
of 51.92 to 38.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d9 | d19 | d22 | d26 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.15 | 2.91 | 51.925 | 14.53 | 13.59 | 2.5 | 2.58 | 20.28 | -0.014348 |
| 2 | 19.46 | 2.91 | 47.69 | 8.96 | 10.07 | 3.2 | 2.86 | 22.82 | -0.036306 |
| 3 | 27.16 | 2.91 | 38.5 | 2.47 | 3.26 | 4.99 | 3.26 | 27.44 | -0.069647 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.257 | 1.4 | 1.7676 / 48.5 | element 1 |
| 2 | 16.961 | 0.2 | 1.5392 / 41.2 | element 2 |
| 3 | 13.123 | 10.23 | air | asphere |
| 4 | 420.458 | 1.3 | 1.49845 / 81.6 | element 3 |
| 5 | 23.062 | 0.3 | air |  |
| 6 | 23.344 | 4.47 | 1.79535 / 28.4 | element 4 |
| 7 | 52.437 | d7 | air |  |
| 8 | 28.459 | 2.04 | 1.59666 / 35.4 | element 5 |
| 9 | 49.133 | d9 | air |  |
| 10 | 444.893 | 3.11 | 1.77173 / 49.2 | element 6, asphere |
| 11 | -93.671 | 0.33 | air | asphere |
| 12 | -13079.093 | 7.62 | 1.48914 / 70.4 | element 7 |
| 13 | 380.047 | 3 | air |  |
| 14 | infinity | 2 | air | stop |
| 15 | 22.868 | 1 | 2.00912 / 29.1 | element 8 |
| 16 | 14.069 | 6.41 | 1.49845 / 81.6 | element 9 |
| 17 | -329.638 | 1.19 | air |  |
| 18 | 29.873 | 6.64 | 1.49856 / 81.6 | element 10, asphere |
| 19 | -22.949 | d19 | air | asphere |
| 20 | -58.208 | 3.28 | 1.95825 / 18 | element 11 |
| 21 | -20.03 | 1 | 1.75453 / 35.3 | element 12 |
| 22 | 19.977 | d22 | air |  |
| 23 | 24.912 | 7.96 | 1.4381 / 95.1 | element 13 |
| 24 | -27.915 | 0.84 | air |  |
| 25 | -226.716 | 1.2 | 1.85639 / 40.1 | element 14, asphere |
| 26 | 57.933 | d26 | air | asphere |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.955177 | 1.82656E-05 | -1.544E-08 | 1.75241E-10 | -3.82009E-13 | 0 |
| 10 | 0 | -4.02612E-05 | 8.20288E-09 | 1.86866E-10 | 7.30541E-12 | -2.92094E-14 |
| 11 | 0 | -3.39303E-05 | 2.36973E-08 | 7.24092E-10 | 0 | 0 |
| 18 | 0 | -1.85135E-05 | 1.90528E-08 | 7.78598E-12 | 0 | 0 |
| 19 | 0 | 1.03979E-05 | -6.05762E-08 | 6.54734E-10 | -6.41718E-12 | 1.69993E-14 |
| 25 | 0 | -1.38512E-05 | 2.1689E-07 | -9.98232E-10 | 1.26607E-12 | 0 |
| 26 | 0 | 6.46925E-06 | 1.78708E-07 | -3.67381E-10 | -1.74492E-12 | 5.92223E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.15 | mm | 0.0646 | printed | TABLE-US-00021 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 51.925 deg, position 1 | 20.61 | mm | 0.412 | printed | TABLE-US-00021 or the text next to it |
| f_2 | focal length | position 2 | 19.46 | mm | 0.0778 | printed | TABLE-US-00021 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 47.69 deg, position 2 | 21.37 | mm | 0.427 | printed | TABLE-US-00021 or the text next to it |
| f_3 | focal length | position 3 | 27.16 | mm | 0.109 | printed | TABLE-US-00021 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 38.5 deg, position 3 | 21.61 | mm | 0.432 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, aspheric
  terms.
- **Doubtful values** `ih_1` (calculated 18.7268), `ih_2` (calculated 20.6668), `ih_3` (calculated
  22.65): the printed height is that without distortion.
- Index: the patent says that the index is at the d line, but 11 of the 13 materials are known
  glasses or plastics that have this index at the e line (546.1 nm), and none fits the d line. For
  example, 1.48914 is the glass or plastic with 1.48749 at the d line. So the line named in the
  patent is probably wrong. It is kept here as printed.
