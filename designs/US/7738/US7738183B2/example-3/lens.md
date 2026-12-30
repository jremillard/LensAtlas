# Zoom lens, 7 elements, 6.3 to 22.201 mm, f/2.9 to 5.93

- lens: US7738183B2/example-3
- source: US7738183B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.3 to 22.201
- f_number: 2.9 to 5.93
- half_field_deg: 36.28 to 11.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 7 elements and 3 aspheric surfaces. The focal length is 6.3 to 22.201 mm at f/2.9
to 5.93, with a half field of 36.28 to 11.77 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 6.3 | 2.89999 | 36.2834 | 17.31788 | 6.34627 | 4.45454 | 0.496182 |
| 2 | 13.80676 | 4.37269 | 18.5199 | 5.25253 | 16.72887 | 3.17838 | 0.486039 |
| 3 | 22.20083 | 5.935 | 11.7679 | 0.95087 | 26.27421 | 2.73948 | 0.466999 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.809 | 1.55 | 1.901355 / 31.6 | element 1, asphere |
| 2 | 6.469 | 2.13 | air | asphere |
| 3 | 11.628 | 1.8 | 2.1 / 17 | element 2 |
| 4 | 25.073 | d4 | air |  |
| 5 | infinity | -0.5 | air | stop |
| 6 | 5.919 | 2.75 | 1.83 / 59 | element 3, asphere |
| 7 | 26.13 | 0.65 | 1.733997 / 51.5 | element 4 |
| 8 | 5.024 | 1.33 | air |  |
| 9 | 24.282 | 0.6 | 1.922864 / 21.3 | element 5 |
| 10 | 8.24 | 1.6 | 1.83 / 59 | element 6 |
| 11 | -21.16 | d11 | air |  |
| 12 | 15.952 | 1.75 | 1.83 / 59 | element 7 |
| 13 | 171.4 | d13 | air |  |
| 14 | infinity | 1.3 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -29.8536 | 4.54933E-05 | -2.77291E-07 | -1.03539E-09 | 1.05764E-11 |
| 2 | -1.41184 | 3.65801E-04 | -1.83309E-07 | 1.5568E-09 | -2.81133E-10 |
| 6 | -0.420003 | 3.30837E-06 | -1.0899E-06 | 1.75861E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.3 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.81187 | mm | 0.0232 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 13.80676 | mm | 0.0552 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.53571 | mm | 0.0181 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 22.20083 | mm | 0.0888 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.09681 | mm | 0.0164 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 4.06381). The
  printed number is the sum of the printed spaces; the paraxial focus of a ray tracer lies 0.03 mm
  in front of that plane.
