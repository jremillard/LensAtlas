# Zoom lens, 9 elements, 6.63 to 44.37 mm, f/3.41 to 4.78

- lens: US7719774B2/example-6
- source: US7719774B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.63 to 44.37
- f_number: 3.41 to 4.78
- half_field_deg: 33.66 to 4.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 6.63 to
44.37 mm at f/3.41 to 4.78, with a half field of 33.66 to 4.87 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 6.63 | 3.41 | 33.66 | 0.28 | 13.05 | 6.15 | 4.18 |
| 2 | 17.1 | 4.73 | 12.98 | 5.68 | 6.95 | 12.7 | 4.99 |
| 3 | 44.37 | 4.78 | 4.87 | 12.52 | 1.85 | 13.65 | 3.04 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.454 | 0.8 | 1.84666 / 23.78 | element 1 |
| 2 | 12.865 | 3.88 | 1.59201 / 67.07 | element 2 |
| 3 | -58.235 | d3 | air | asphere |
| 4 | -125.071 | 0.9 | 1.83481 / 42.71 | element 3, asphere |
| 5 | 7.28 | 1.86 | air | asphere |
| 6 | -42.769 | 0.7 | 1.883 / 40.76 | element 4 |
| 7 | 10.119 | 0.21 | air |  |
| 8 | 8.75 | 1.79 | 1.94595 / 17.98 | element 5 |
| 9 | 30.74 | d9 | air |  |
| 10 | infinity | -0.1 | air | stop |
| 11 | 5.514 | 2.47 | 1.58313 / 59.38 | element 6, asphere |
| 12 | -19.113 | 0.1 | air | asphere |
| 13 | 8.251 | 1.73 | 1.762 / 40.1 | element 7 |
| 14 | -15.102 | 0.4 | 1.74077 / 27.79 | element 8 |
| 15 | 3.763 | d15 | air |  |
| 16 | 18.149 | 1.89 | 1.7432 / 49.34 | element 9, asphere |
| 17 | -82.182 | d17 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.42732E-05 | -2.68713E-08 | -3.70576E-10 | 2.33544E-12 |
| 4 | 0 | -5.85214E-04 | 3.55846E-05 | -7.7962E-07 | 6.21999E-09 |
| 5 | 0.286 | -7.63152E-04 | 4.21741E-05 | -2.59939E-07 | 1.70717E-08 |
| 11 | -0.783 | 3.23319E-05 | 8.85408E-06 | 1.44538E-06 | 7.70421E-10 |
| 12 | 0 | 5.78909E-04 | 7.07219E-06 | 2.01554E-06 | 6.51954E-09 |
| 16 | 0 | 7.79852E-05 | 1.06241E-05 | -6.34354E-07 | 1.43679E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.63 | mm | 0.0265 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.677 | mm | 0.0227 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 17.1 | mm | 0.0684 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.466 | mm | 0.0259 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 44.37 | mm | 0.177 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.523 | mm | 0.0222 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 4.55995). The
  printed values are about 0.04 mm longer than the sum of the printed spaces behind the last lens;
  the calculated paraxial focus agrees with that sum.
