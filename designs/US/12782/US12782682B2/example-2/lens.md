# Zoom lens, 14 elements, 17 to 27.16 mm, f/2.91

- lens: US12782682B2/example-2
- source: US12782682B2
- example: Example 2, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17 to 27.16
- f_number: 2.91
- half_field_deg: 50.48 to 38.48
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Group Corporation from the patent "Zoom lens and imaging apparatus". It has 14
elements and 7 aspheric surfaces. The focal length is 17 to 27.16 mm at f/2.91, with a half field of
50.48 to 38.48 degrees. The table gives 3 positions.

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
| 1 | 17 | 2.91 | 50.485 | 13.8 | 12.86 | 2.5 | 2.83 | 19.18 | -0.003688 |
| 2 | 19.96 | 2.91 | 46.945 | 8.86 | 9.97 | 3.01 | 2.96 | 21.43 | -0.001457 |
| 3 | 27.16 | 2.91 | 38.475 | 2.82 | 3.61 | 4.21 | 3.27 | 26.27 | -0.044781 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.558 | 1.4 | 1.7676 / 48.5 | element 1 |
| 2 | 16.491 | 0.2 | 1.5392 / 41.2 | element 2 |
| 3 | 12.964 | 10.14 | air | asphere |
| 4 | 393.441 | 1.3 | 1.49845 / 81.6 | element 3 |
| 5 | 27.021 | 0.3 | air |  |
| 6 | 25.187 | 4.3 | 1.79535 / 28.4 | element 4 |
| 7 | 64.197 | d7 | air |  |
| 8 | 37.704 | 1.88 | 1.59666 / 35.4 | element 5 |
| 9 | 72.362 | d9 | air |  |
| 10 | 62.265 | 2.43 | 1.77173 / 49.2 | element 6, asphere |
| 11 | -521.292 | 0.8 | air | asphere |
| 12 | -2139.696 | 7.62 | 1.48914 / 70.4 | element 7 |
| 13 | 128.774 | 3 | air |  |
| 14 | infinity | 2 | air | stop |
| 15 | 21.681 | 1 | 2.00912 / 29.1 | element 8 |
| 16 | 13.151 | 6.86 | 1.49845 / 81.6 | element 9 |
| 17 | -82.252 | 0.3 | air |  |
| 18 | 32.296 | 5.98 | 1.49856 / 81.6 | element 10, asphere |
| 19 | -25.394 | d19 | air | asphere |
| 20 | -51.784 | 3.47 | 1.95825 / 18 | element 11 |
| 21 | -18.3 | 1 | 1.75453 / 35.3 | element 12 |
| 22 | 18.959 | d22 | air |  |
| 23 | 25.957 | 7.87 | 1.4381 / 95.1 | element 13 |
| 24 | -29.2 | 0.7 | air |  |
| 25 | -1106.155 | 1.2 | 1.85639 / 40.1 | element 14, asphere |
| 26 | 55.767 | d26 | air | asphere |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.958217 | 2.06497E-05 | -1.93565E-08 | 1.92414E-10 | -4.33503E-13 | 0 |
| 10 | 0 | -1.93546E-05 | -6.61506E-08 | 1.77187E-10 | 3.85267E-12 | -1.24481E-14 |
| 11 | 0 | -1.50613E-05 | -6.49155E-08 | 6.36811E-10 | 0 | 0 |
| 18 | 0 | -1.19051E-05 | 1.82771E-08 | -4.24299E-12 | 0 | 0 |
| 19 | 0 | 5.46437E-06 | -6.71633E-08 | 1.61367E-10 | -3.24151E-12 | 7.59986E-16 |
| 25 | 0 | -2.23802E-05 | 2.26054E-07 | -9.55307E-10 | 1.49677E-12 | 0 |
| 26 | 0 | -5.69546E-06 | 1.8647E-07 | -4.72863E-10 | -8.10316E-13 | 4.19372E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17 | mm | 0.068 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 50.485 deg, position 1 | 20.61 | mm | 0.412 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 19.96 | mm | 0.0798 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 46.945 deg, position 2 | 21.37 | mm | 0.427 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 27.16 | mm | 0.109 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 38.475 deg, position 3 | 21.59 | mm | 0.432 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, aspheric
  terms.
- **Doubtful values** `ih_1` (calculated 18.757), `ih_2` (calculated 20.5281), `ih_3` (calculated
  22.3187): the printed height is that without distortion.
- Index: the patent says that the index is at the d line, but 11 of the 13 materials are known
  glasses or plastics that have this index at the e line (546.1 nm), and none fits the d line. For
  example, 1.48914 is the glass or plastic with 1.48749 at the d line. So the line named in the
  patent is probably wrong. It is kept here as printed.
