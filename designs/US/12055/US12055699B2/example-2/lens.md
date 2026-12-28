# Zoom lens, 17 elements, 72.075 to 291.184 mm, f/4.12 to 5.77

- lens: US12055699B2/example-2
- source: US12055699B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.075 to 291.184
- f_number: 4.12 to 5.77
- half_field_deg: 10.8 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 17
elements and 2 aspheric surfaces. The focal length is 72.075 to 291.184 mm at f/4.12 to 5.77, with a
half field of 10.8 to 2.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d23 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72.075 | 4.12 | 10.8 | 1.285 | 14.647 | 6.015 | 12.943 | 2.52 |
| 2 | 144.15 | 5.2 | 5.5 | 43.002 | 6.105 | 8.482 | 12.086 | 13.722 |
| 3 | 291.184 | 5.77 | 2.8 | 81.265 | 1.786 | 16.446 | 2.27 | 22.611 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 250.87223 | 2 | 1.8061 / 33.27 | element 1 |
| 2 | 105.30174 | 5.927 | 1.48749 / 70.42 | element 2 |
| 3 | -303.5276 | 0.1 | air |  |
| 4 | 87.46594 | 4.389 | 1.497 / 81.59 | element 3 |
| 5 | 399.65657 | d5 | air |  |
| 6 | 140.62589 | 2.785 | 1.48749 / 70.42 | element 4 |
| 7 | -140.62589 | 8.374 | air |  |
| 8 | infinity | 1.01 | 1.83481 / 42.74 | element 5 |
| 9 | 18.3354 | 3.05 | 1.89286 / 20.36 | element 6 |
| 10 | 36.43153 | 2.712 | air |  |
| 11 | -31.28675 | 1 | 1.91082 / 35.25 | element 7 |
| 12 | -79.39477 | d12 | air |  |
| 13 | infinity | 0.75 | air | stop |
| 14 | 19.98987 | 4.043 | 1.58313 / 59.38 | element 8, asphere |
| 15 | 97.37526 | 6.858 | air | asphere |
| 16 | 35.73001 | 1 | 1.883 / 39.22 | element 9 |
| 17 | 13.9411 | 5.223 | 1.497 / 81.59 | element 10 |
| 18 | -241.76478 | d18 | air |  |
| 19 | 132.4569 | 2.361 | 1.788 / 47.37 | element 11 |
| 20 | -50.27079 | 0.86 | air |  |
| 21 | -23.33672 | 1.01 | 1.6398 / 34.47 | element 12 |
| 22 | 23.33672 | 3.75 | 1.8707 / 40.73 | element 13 |
| 23 | -43.37114 | d23 | air |  |
| 24 | 76.20188 | 1 | 1.741 / 52.64 | element 14 |
| 25 | 17.84587 | 1.707 | air |  |
| 26 | -965.00477 | 3.782 | 1.64769 / 33.79 | element 15 |
| 27 | -13.93074 | 1 | 1.788 / 47.37 | element 16 |
| 28 | infinity | d28 | air |  |
| 29 | -47.33994 | 2.692 | 1.91082 / 35.25 | element 17 |
| 30 | -29.43105 | 26.295 | air |  |
| 31 | infinity | 2.85 | 1.54763 / 54.98 |  |
| 32 | infinity | 1.118 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 14 | 0 | -1.9928253E-06 | -8.7170296E-07 | 2.303545E-07 | -3.4175125E-08 | 2.1044007E-09 | 4.0533371E-12 | -5.2428824E-12 |
| 15 | 0 | 8.5881366E-06 | -1.104125E-06 | 2.8920056E-07 | -4.3448393E-08 | 3.2281461E-09 | -8.4229097E-11 | -2.4193979E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.075 | mm | 0.288 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 144.15 | mm | 0.577 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 291.184 | mm | 1.16 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
