# Zoom lens, 18 elements, 16.646 to 33.748 mm, f/4.52 to 6.66

- lens: US12663622B2/example-3
- source: US12663622B2
- example: Example 3, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.646 to 33.748
- f_number: 4.52 to 6.66
- half_field_deg: 53.36 to 32.31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, and image capture device and interchangeable lens unit including the zoom lens system". It
has 18 elements and 4 aspheric surfaces. The focal length is 16.646 to 33.748 mm at f/4.52 to 6.66,
with a half field of 53.36 to 32.31 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d21 | d25 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 16.6464 | 4.52204 | 53.3567 | 21.0889 | 2.6476 | 8.3011 | 13.4 |
| 2 | 23.7126 | 5.41018 | 41.9422 | 10.0595 | 2.1578 | 9.9207 | 21.064 |
| 3 | 33.7484 | 6.65977 | 32.3066 | 2.1989 | 1.817 | 10.04 | 33.9549 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.2783 | 1.5 | 1.8042 / 46.5 | element 1 |
| 2 | 17.1612 | 3.9751 | air |  |
| 3 | 22.5736 | 3.4 | 1.5338 / 55.6 | element 2, asphere |
| 4 | 10.6408 | 8.6783 | air | asphere |
| 5 | -58.711 | 1.2 | 1.59283 / 68.6 | element 3 |
| 6 | 42.335 | 0.3191 | air |  |
| 7 | 27.7119 | 4.1959 | 1.6796 / 31.6 | element 4 |
| 8 | -70.1409 | d8 | air |  |
| 9 | infinity | 1.4 | air | stop |
| 10 | 15.5563 | 1.5 | 1.77687 / 49.5 | element 5 |
| 11 | 7.4383 | 0.01 | 1.56732 / 42.8 | element 6 |
| 12 | 7.4383 | 4.9493 | 1.69977 / 40.7 | element 7 |
| 13 | -24.233 | 0.842 | air |  |
| 14 | -17.4116 | 0.6 | 2.001 / 29.1 | element 8 |
| 15 | 14.8239 | 0.01 | 1.56732 / 42.8 | element 9 |
| 16 | 14.8239 | 2.9727 | 1.497 / 81.6 | element 10 |
| 17 | -48.5478 | 0.2 | air |  |
| 18 | 75.2259 | 6.5088 | 1.55332 / 71.7 | element 11, asphere |
| 19 | -13.2281 | 0.2 | air | asphere |
| 20 | 330.8196 | 1.97 | 1.79808 / 21.6 | element 12 |
| 21 | -43.8064 | d21 | air |  |
| 22 | 249.3646 | 3.9936 | 1.94595 / 18 | element 13 |
| 23 | -22.3314 | 0.01 | 1.56732 / 42.8 | element 14 |
| 24 | -22.3314 | 0.6 | 1.92119 / 24 | element 15 |
| 25 | 22.6618 | d25 | air |  |
| 26 | -65.5935 | 8.2174 | 1.59283 / 68.6 | element 16 |
| 27 | -13.6778 | 0.01 | 1.56732 / 42.8 | element 17 |
| 28 | -13.6778 | 1.2 | 1.82937 / 39.4 | element 18 |
| 29 | -40.5058 | d29 | air |  |
| 30 | infinity | 2.1 | 1.5168 / 64.2 |  |
| 31 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0.362278 | -1.03419E-05 | -4.28353E-08 | 1.31865E-09 | -1.51096E-11 | 6.52429E-14 | -1.02684E-16 |
| 4 | -0.950528 | 2.61201E-05 | -3.58785E-07 | 1.20063E-08 | -1.65948E-10 | 9.98254E-13 | -2.26681E-15 |
| 18 | 0 | -6.96842E-05 | -2.72178E-09 | 2.72327E-09 | 2.23474E-11 | 0 | 0 |
| 19 | 0 | 1.77423E-06 | -8.19141E-08 | -3.97632E-09 | 4.81693E-11 | -3.57031E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.6464 | mm | 0.0666 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.05659 | mm | 0.00832 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 53.3567 deg, position 1 | 20 | mm | 0.4 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 23.7126 | mm | 0.0949 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 33.7484 | mm | 0.135 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | -0.09295 | mm | 0.0169 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_1`
  (calculated 1.05358), `bf_3` (calculated 0.899828). The patent means something else, or the number
  was misread.
