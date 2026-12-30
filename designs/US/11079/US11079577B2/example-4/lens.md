# Zoom lens, 15 elements, 22.7 to 67.9 mm, f/2.92

- lens: US11079577B2/example-4
- source: US11079577B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.7 to 67.9
- f_number: 2.92
- half_field_deg: 45.4 to 17.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Variable magnification optical system, optical
apparatus, and method for producing variable magnification optical system". It has 15 elements and 4
aspheric surfaces. The focal length is 22.7 to 67.9 mm at f/2.92, with a half field of 45.4 to 17.64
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
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d20 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 22.7 | 2.92 | 45.4 | 64.761 | 2.5 | 12.355 | 4.172 | 13.703387 |
| 2 | 50 | 2.92 | 24.01 | 16.002 | 10.994 | 28.806 | 3.955 | 19.415959 |
| 3 | 67.9 | 2.92 | 17.64 | 3.958 | 21.579 | 14.836 | 2 | 30.990456 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200 | 2.9 | 1.74389 / 49.53 | element 1 |
| 2 | 27.7802 | 14.448 | air | asphere |
| 3 | 1296.6773 | 2.1 | 1.69343 / 53.3 | element 2, asphere |
| 4 | 34.8575 | 9.043 | 1.85 / 27.03 | element 3 |
| 5 | 174.0595 | d5 | air |  |
| 6 | 96.786 | 6.874 | 1.804 / 46.6 | element 4 |
| 7 | -52.4305 | 1.5 | 1.84666 / 23.8 | element 5 |
| 8 | -177.3376 | 1 | air |  |
| 9 | 43.5282 | 1.5 | 1.84666 / 23.8 | element 6 |
| 10 | 26.9388 | 11.032 | 1.59319 / 67.9 | element 7 |
| 11 | -99.1173 | d11 | air |  |
| 12 | infinity | 2.808 | air | stop |
| 13 | -44.365 | 1.3 | 1.804 / 46.6 | element 8 |
| 14 | 71.1308 | 1.016 | air |  |
| 15 | 416.3908 | 1.3 | 1.71999 / 50.27 | element 9 |
| 16 | 23.6979 | 5.43 | 1.80809 / 22.74 | element 10 |
| 17 | -136.8595 | 7.916 | air |  |
| 18 | 2542.1309 | 1.5 | 1.902 / 25.26 | element 11 |
| 19 | 30.4377 | 6.844 | 1.59319 / 67.9 | element 12 |
| 20 | -35.3418 | d20 | air |  |
| 21 | 43.9437 | 6.5 | 1.48749 / 70.32 | element 13 |
| 22 | -380.1806 | d22 | air |  |
| 23 | -107.1075 | 8.5 | 1.55332 / 71.68 | element 14, asphere |
| 24 | -86.8745 | 7.112 | air |  |
| 25 | -22.863 | 1.5 | 1.67798 / 54.89 | element 15 |
| 26 | -40.7153 | d26 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1 | 3.03915E-06 | 2.46295E-09 | -2.53532E-12 | 3.74583E-15 | -6.349E-19 |
| 3 | 0 | -2.78528E-07 | -3.14446E-10 | 3.58529E-13 | -1.27209E-16 | 0 |
| 23 | 0 | 6.52833E-06 | 1.33655E-08 | -7.01957E-12 | 5.45626E-14 | 0 |
| 26 | 0 | -2.26773E-06 | -1.49552E-09 | 2.69475E-11 | -3.21917E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.7 | mm | 0.0908 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.71 | mm | 0.0548 | printed | lens table of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 45.4 deg, position 1 | 19.27 | mm | 0.385 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.42 | mm | 0.0777 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 30.99 | mm | 0.124 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
