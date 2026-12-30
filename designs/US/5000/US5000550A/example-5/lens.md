# Zoom lens, 12 elements, 67.95 to 35.93 mm, f/2.83

- lens: US5000550A/example-5
- source: US5000550A
- example: Example 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 67.95 to 35.93
- f_number: 2.83
- half_field_deg: 17.5 to 31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide-angle type zoom lens having inner-focus
lens". It has 12 elements and one aspheric surface. The focal length is 67.95 to 35.93 mm at f/2.83,
with a half field of 17.5 to 31 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d17 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 67.95 | 2.828 | 17.5 | 1 | 16.62 | 3.3 | 58.352086 |
| 2 | 52.08 | 2.828 | not given | 13.2 | 10.01 | 9.91 | 52.505002 |
| 3 | 35.93 | 2.828 | 31 | 37.12 | 3.4 | 16.52 | 46.659447 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.545 | 2.2 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 36.661 | 14.68 | air |  |
| 3 | -120.365 | 1.8 | 1.883 / 40.8 | element 2 |
| 4 | 54.024 | 1.7 | air |  |
| 5 | 60.717 | 3.97 | 1.84666 / 23.9 | element 3 |
| 6 | -6989.016 | d6 | air |  |
| 7 | 90.513 | 1.5 | 1.84666 / 23.9 | element 4 |
| 8 | 35.995 | 6.13 | 1.6968 / 55.5 | element 5 |
| 9 | -117.445 | 0.15 | air |  |
| 10 | 58.981 | 3.08 | 1.7725 / 49.6 | element 6 |
| 11 | 115.128 | 0.15 | air |  |
| 12 | 49.513 | 4.48 | 1.6968 / 55.5 | element 7 |
| 13 | 1229.061 | d13 | air |  |
| 14 | -110.357 | 3.37 | 1.78472 / 25.7 | element 8 |
| 15 | -34.261 | 1.3 | 1.65844 / 50.9 | element 9 |
| 16 | 60.882 | 2.87 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | -129.95 | 1.3 | 1.84666 / 23.9 | element 10 |
| 19 | 42.128 | 2.33 | air |  |
| 20 | -123.711 | 2.27 | 1.6968 / 55.5 | element 11 |
| 21 | -52.154 | 0.15 | air |  |
| 22 | 62.882 | 4.63 | 1.7725 / 49.6 | element 12 |
| 23 | -62.882 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A8 | A10 |
|---|---|---|---|
| 1 | 0 | -1.68E-11 | 5.64E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 67.95 | mm | 0.272 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | -100.38 | mm | 0.402 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 52.08 | mm | 0.208 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 35.93 | mm | 0.144 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 58.3521). The
  patent means something else, or the number was misread.
