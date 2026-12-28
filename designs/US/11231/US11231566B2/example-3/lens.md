# Zoom lens, 13 elements, 24.72 to 67.9 mm, f/4

- lens: US11231566B2/example-3
- source: US11231566B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 67.9
- f_number: 4
- half_field_deg: 43.5 to 16.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for producing variable magnification optical system". It has 13 elements and 7
aspheric surfaces. The focal length is 24.72 to 67.9 mm at f/4, with a half field of 43.5 to 16.4
degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d19 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4 | 43.5 | 2 | 25.688 | 3.296 | 13.398 |
| 2 | 46.31 | 4 | 23.5 | 21.368 | 8.326 | 3.36 | 23.808 |
| 3 | 67.9 | 4 | 16.4 | 35.662 | 2.837 | 1.742 | 34.489 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.76586 | 2.265 | 1.91255 / 19.4 | element 1 |
| 2 | 66.23033 | 7.686 | 1.72916 / 54.6 | element 2 |
| 3 | 2195.991 | d3 | air |  |
| 4 | 277.38836 | 2 | 1.88079 / 37.3 | element 3, asphere |
| 5 | 17.49175 | 8.77 | air | asphere |
| 6 | -57.48461 | 1.5 | 1.49782 / 82.6 | element 4 |
| 7 | 51.02263 | 0.15 | air |  |
| 8 | 35.0647 | 4.055 | 2.0437 / 27.2 | element 5 |
| 9 | 245.04447 | d9 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | 26.08134 | 2.954 | 1.4971 / 81.5 | element 6, asphere |
| 12 | 64.38198 | 0.15 | air |  |
| 13 | 42.81458 | 3 | 1.85896 / 22.7 | element 7 |
| 14 | -408.89472 | 1.73 | air |  |
| 15 | 33.86607 | 4.307 | 1.49782 / 82.6 | element 8 |
| 16 | -67.66664 | 1.5 | 1.85896 / 22.7 | element 9 |
| 17 | 20.59315 | 3.307 | air |  |
| 18 | 24.88849 | 5.009 | 1.4971 / 81.5 | element 10, asphere |
| 19 | -20.31236 | d19 | air | asphere |
| 20 | -55.34887 | 2.804 | 1.92119 / 24 | element 11 |
| 21 | -30.11397 | 1.627 | air |  |
| 22 | -37.35916 | 1.5 | 1.79864 / 45.4 | element 12, asphere |
| 23 | 56.50097 | d23 | air | asphere |
| 24 | -115.79135 | 1.614 | 1.48749 / 70.3 | element 13 |
| 25 | -121.94772 | 13 | air |  |
| 26 | infinity | 1.5 | 1.5168 / 64.1 |  |
| 27 | infinity | 0.101 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 8.89487E-06 | -5.32351E-08 | 1.1534E-10 | -9.61968E-14 |
| 5 | -1 | 3.06664E-05 | 4.1974E-08 | -3.7817E-10 | 1.10549E-12 |
| 11 | 0 | -1.43493E-05 | -1.64931E-08 | -1.16757E-10 | 5.0694E-13 |
| 18 | 0 | -5.15936E-06 | -8.80397E-08 | 2.0454E-09 | -5.99297E-12 |
| 19 | 0 | 3.60122E-05 | -1.84722E-07 | 2.16592E-09 | -2.51269E-12 |
| 22 | 0 | 3.47799E-05 | -5.63856E-07 | 5.11223E-09 | -2.14413E-11 |
| 23 | 0 | 4.08762E-05 | -4.22039E-07 | 3.84567E-09 | -1.33757E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 14.601 | mm | 0.0584 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.5 deg, position 1 | 21.7 | mm | 0.434 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 46.31 | mm | 0.185 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 14.601 | mm | 0.0584 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power | position 3 | 14.601 | mm | 0.0584 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
