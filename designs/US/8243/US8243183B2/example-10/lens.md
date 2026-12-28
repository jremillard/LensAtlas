# Zoom lens, 11 elements, 5.07 to 23.87 mm, f/3.58 to 5.15

- lens: US8243183B2/example-10
- source: US8243183B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 23.87
- f_number: 3.58 to 5.15
- half_field_deg: 40.1 to 8.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus". It has 11 elements
and 6 aspheric surfaces. The focal length is 5.07 to 23.87 mm at f/3.58 to 5.15, with a half field
of 40.1 to 8.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.07 | 3.58 | 40.105 | 0.55 | 8.53 | 8.16 | 2.79 | 3.1 |
| 2 | 12.7 | 5.16 | 16.045 | 6.43 | 2.65 | 4.72 | 7.23 | 2.1 |
| 3 | 23.87 | 5.15 | 8.945 | 8.46 | 0.62 | 0.2 | 11.65 | 2.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.535 | 0.6 | 2.00069 / 25.46 | element 1 |
| 2 | 7.949 | 2.91 | air |  |
| 3 | infinity | 8.2 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 20.837 | 2.66 | 1.6779 / 55.34 | element 2, asphere |
| 6 | -11.817 | d6 | air | asphere |
| 7 | -12.967 | 0.48 | 1.83481 / 42.71 | element 3, asphere |
| 8 | 31.999 | 0.28 | air | asphere |
| 9 | 380.141 | 1.45 | 1.92286 / 20.88 | element 4 |
| 10 | -10.697 | 0.49 | 1.883 / 40.76 | element 5 |
| 11 | 62.33 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 7.097 | 3.1 | 1.497 / 81.54 | element 6, asphere |
| 14 | -17.564 | 0.1 | air | asphere |
| 15 | 12.573 | 0.5 | 1.7859 / 44.2 | element 7 |
| 16 | 8.702 | 2.8 | 1.497 / 81.54 | element 8 |
| 17 | -15.558 | 0.28 | air |  |
| 18 | 11.53 | 2 | 1.76182 / 26.52 | element 9 |
| 19 | -9.107 | 0.48 | 2.00069 / 25.46 | element 10 |
| 20 | 4.4 | d20 | air |  |
| 21 | -53.517 | 1.66 | 1.51633 / 64.14 | element 11 |
| 22 | -9.932 | d22 | air |  |
| 23 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 2.647 | -8.16298E-05 | -2.0404E-07 | 2.26571E-08 | -1.13361E-09 |
| 6 | -0.114 | 4.85518E-05 | -4.17413E-07 | 4.52479E-08 | -1.36138E-09 |
| 7 | 0.38 | -1.34104E-04 | 1.44029E-05 | -2.34216E-07 | -6.62574E-09 |
| 8 | -7.713 | -3.02131E-04 | 1.62333E-05 | -6.81665E-08 | -2E-08 |
| 13 | -0.38 | -2.34895E-04 | 4.17991E-06 | 2.92056E-07 | -8.84243E-10 |
| 14 | 2.063 | 5.34754E-04 | 1.22465E-06 | 5.29461E-07 | -1.09611E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.0203 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.63 | mm | 0.0185 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.105 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 12.7 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.63 | mm | 0.0145 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 23.87 | mm | 0.0955 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.73 | mm | 0.0149 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `bf_2` (calculated 3.66196), `bf_3` (calculated 3.79097): printed BF is a
  nominal value (rounded d spaces); paraxial focus differs by a few hundredths.
