# Zoom lens, 11 elements, 18.5 to 53.4 mm, f/3.65 to 5.91

- lens: US7599123B2/example-6
- source: US7599123B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.4
- f_number: 3.65 to 5.91
- half_field_deg: 38.75 to 14.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus and method for
varying focal length". It has 11 elements and 2 aspheric surfaces. The focal length is 18.5 to 53.4
mm at f/3.65 to 5.91, with a half field of 38.75 to 14.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d10 | d14 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.65 | 38.75 | 28.375 | 1.683 | 13.736 | 38.618288 |
| 2 | 34.97 | 3.65 | 22.45 | 8.244 | 8.198 | 7.162 | 51.230745 |
| 3 | 53.4 | 5.91 | 14.95 | 1.722 | 13.271 | 2.148 | 65.950456 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.011 | 2 | 1.5168 / 64.12 | element 1 |
| 2 | 16 | 0.1 | 1.55389 / 38.09 | element 2 |
| 3 | 13.602 | 8.4 | air | asphere |
| 4 | 292.137 | 1 | 1.5168 / 64.12 | element 3 |
| 5 | 30.436 | 1.2 | air |  |
| 6 | 24.214 | 2.9 | 1.78472 / 25.68 | element 4 |
| 7 | 39.056 | d7 | air |  |
| 8 | 22.229 | 4 | 1.58913 / 61.18 | element 5, asphere |
| 9 | -22.229 | 1 | 1.78472 / 25.68 | element 6 |
| 10 | -46.548 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | -53.27 | 2 | 1.79504 / 28.69 | element 7 |
| 13 | -17.938 | 0.9 | 1.71999 / 50.24 | element 8 |
| 14 | 49.018 | d14 | air |  |
| 15 | -326.255 | 2.9 | 1.5168 / 64.12 | element 9 |
| 16 | -23.868 | 0.1 | air |  |
| 17 | 72.921 | 4.9 | 1.5168 / 64.12 | element 10 |
| 18 | -14.233 | 1 | 1.64769 / 33.79 | element 11 |
| 19 | -65.879 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 2.3525E-05 | 3.5515E-08 | 1.1918E-11 | 2.1618E-13 |
| 8 | -1 | -3.4451E-06 | -1.112E-08 | -5.4552E-11 | -1.3487E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.62 | mm | 0.154 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 34.97 | mm | 0.14 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.235 | mm | 0.205 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.959 | mm | 0.264 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- Field: the plots of the patent are labelled up to these angles.
