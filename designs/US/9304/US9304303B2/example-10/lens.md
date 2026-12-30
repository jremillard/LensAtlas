# Zoom lens, 12 elements, 4.11 to 140.28 mm, f/3.01 to 5.9

- lens: US9304303B2/example-10
- source: US9304303B2
- example: Example 10, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.11 to 140.28
- f_number: 3.01 to 5.9
- half_field_deg: 44.25 to 1.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by KONICA MINOLTA, INC. from the patent "Zoom lens system, imaging optical device, and
digital apparatus". It has 12 elements and 4 aspheric surfaces. The focal length is 4.11 to 140.28
mm at f/3.01 to 5.9, with a half field of 44.25 to 1.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.11 | 3.01 | 44.25 | 1.027 | 39.736 | 6.292 | 6.295 | 2.50576 |
| 2 | 24.01 | 4.89 | 9.45 | 23.596 | 11.108 | 6.678 | 23.628 | 2.514636 |
| 3 | 140.28 | 5.9 | 1.65 | 45.275 | 1.918 | 15.559 | 27.861 | 2.486187 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.999 | 1.413 | 1.90366 / 31.32 | element 1 |
| 2 | 35.944 | 4.685 | 1.497 / 81.61 | element 2 |
| 3 | -1956.105 | 0.1 | air |  |
| 4 | 36.812 | 3.972 | 1.62229 / 53.17 | element 3 |
| 5 | 272.976 | d5 | air |  |
| 6 | -851.086 | 0.6 | 1.91082 / 35.25 | element 4 |
| 7 | 7.856 | 6.249 | air |  |
| 8 | -30.245 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 15.542 | 2.266 | 2.00272 / 19.32 | element 6 |
| 10 | -101.708 | d10 | air | asphere |
| 11 | infinity | 1.15 | air | stop |
| 12 | 10.265 | 3.28 | 1.7433 / 49.33 | element 7, asphere |
| 13 | -32.346 | 4.797 | 1.834 / 37.34 | element 8 |
| 14 | 6.533 | 2.51 | 1.618 / 63.39 | element 9 |
| 15 | 201.541 | 0.769 | air |  |
| 16 | 39.369 | 1.411 | 1.53048 / 55.72 | element 10, asphere |
| 17 | 160.826 | d17 | air | asphere |
| 18 | 17.301 | 2.488 | 1.57098 / 50.8 | element 11 |
| 19 | -27.438 | 1 | 1.90366 / 31.32 | element 12 |
| 20 | 124.407 | d20 | air |  |
| 21 | infinity | 0.6 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -5.0672659E-05 | -8.096314E-09 | -6.4752836E-09 | -8.1677878E-12 |
| 12 | 0.0192 | -4.1532358E-05 | 2.1860484E-07 | -1.4205445E-08 | 2.2199007E-10 |
| 16 | 0 | 2.8338729E-05 | -1.3228681E-05 | 5.9833721E-07 | -2.004057E-08 |
| 17 | 0 | 1.8633951E-04 | -1.0061279E-05 | 4.7437869E-07 | -1.5522887E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.11 | mm | 0.0164 | printed | lens table of Example 10 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.51 | mm | 0.01 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 24.01 | mm | 0.096 | printed | lens table of Example 10 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.51 | mm | 0.012 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 140.28 | mm | 0.561 | printed | lens table of Example 10 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.49 | mm | 0.0701 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
