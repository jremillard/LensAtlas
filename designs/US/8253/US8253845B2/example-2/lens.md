# Zoom lens, 9 elements, 5.17 to 24.39 mm, f/3.7 to 6.05

- lens: US8253845B2/example-2
- source: US8253845B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.17 to 24.39
- f_number: 3.7 to 6.05
- half_field_deg: 41.25 to 8.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujifilm Corporation from the patent "Zoom lens and imaging apparatus". It has 9
elements and 2 aspheric surfaces. The focal length is 5.17 to 24.39 mm at f/3.7 to 6.05, with a half
field of 41.25 to 8.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.17 | 3.7 | 41.25 | 0.3 | 8.999 | 4.423 | 2.733 | 0.002268 |
| 2 | 11.23 | 4.59 | 19.45 | 4.174 | 2.421 | 4.247 | 6.347 | -0.001384 |
| 3 | 24.39 | 6.05 | 8.85 | 10.192 | 0.557 | 12.523 | 3.029 | -0.007283 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.1703 | 0.63 | 1.94595 / 17.98 | element 1 |
| 2 | 14.9504 | 2.37 | 1.83481 / 42.71 | element 2 |
| 3 | infinity | d3 | air |  |
| 4 | 231.8394 | 0.54 | 1.90366 / 31.32 | element 3 |
| 5 | 4.7932 | 1.68 | air |  |
| 6 | infinity | 0.51 | 1.834 / 37.16 | element 4 |
| 7 | 8.8781 | 0.17 | air |  |
| 8 | 7.0183 | 2 | 1.94595 / 17.98 | element 5 |
| 9 | 40.0412 | d9 | air |  |
| 10 | infinity | 0.8 | air | stop |
| 11 | 3.6584 | 3.01 | 1.58913 / 61.14 | element 6 |
| 12 | -16.0421 | 0.6 | 1.92286 / 18.9 | element 7 |
| 13 | infinity | 0.2 | air |  |
| 14 | 6.2951 | 0.89 | 1.60596 / 26.92 | element 8, asphere |
| 15 | 3.643 | d15 | air | asphere |
| 16 | 10.0045 | 1.84 | 1.62299 / 58.16 | element 9 |
| 17 | 37.2256 | d17 | air |  |
| 18 | infinity | 0.85 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 14 | -6.55711029 | 4.01561133E-03 | -1.663955E-02 | 1.07597038E-02 | -7.05822762E-03 | -5.83544908E-05 | 1.77447515E-03 | -8.62716167E-04 |
| 15 | -2.67719074 | 5.45958779E-03 | -1.45360131E-02 | 2.01745582E-02 | -1.64797372E-02 | 5.02068731E-03 | 9.05267254E-04 | -1.01933758E-03 |

| surface | A10 |
|---|---|
| 14 | 1.38288874E-04 |
| 15 | 2.09619936E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.17 | mm | 0.0207 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 11.23 | mm | 0.0449 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 24.39 | mm | 0.0976 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
