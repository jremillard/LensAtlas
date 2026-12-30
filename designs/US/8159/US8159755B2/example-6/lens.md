# Zoom lens, 7 elements, 6 to 24 mm, f/3.67 to 6

- lens: US8159755B2/example-6
- source: US8159755B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 24
- f_number: 3.67 to 6
- half_field_deg: 36.725 to 9.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 7 elements and 6 aspheric surfaces. The focal length is 6 to 24 mm at f/3.67 to 6,
with a half field of 36.725 to 9.17 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 6 | 3.67 | 36.725 | 19.41 | 2.97 | 4.65 |
| 2 | 13.5 | 4.84 | 16.57 | 6.08 | 5.45 | 10.52 |
| 3 | 24 | 6 | 9.17 | 0.4 | 5.64 | 20.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.25 | 0.7 | 1.883 / 40.8 | element 1, asphere |
| 2 | 9.755 | 1.8 | 1.94595 / 17.98 | element 2, asphere |
| 3 | 20.342 | d3 | air | asphere |
| 4 | infinity | -0.4 | air | stop |
| 5 | 5.106 | 2.12 | 1.8061 / 40.73 | element 3, asphere |
| 6 | 13.632 | 1.11 | 1.84666 / 23.78 | element 4 |
| 7 | 4.258 | 2.49 | 1.58313 / 59.38 | element 5 |
| 8 | 9.232 | 0.64 | air | asphere |
| 9 | infinity | 0.1 | air |  |
| 10 | infinity | d10 | air |  |
| 11 | -42.465 | 1.8 | 1.497 / 81.54 | element 6, asphere |
| 12 | -6.455 | d12 | air |  |
| 13 | -12.262 | 0.6 | 1.497 / 81.54 | element 7 |
| 14 | infinity | 0.1 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.2913E-04 | 1.65454E-05 | -2.88882E-07 | 1.63836E-09 |
| 2 | -2.394 | 1.0367E-04 | -2.06447E-05 | 1.96386E-06 | -3.52837E-08 |
| 3 | 0 | -2.10704E-04 | 1.59927E-05 | 1.31718E-07 | -7.70252E-09 |
| 5 | -1.712 | 1.57142E-03 | -1.95305E-05 | 5.49869E-06 | -3.82174E-07 |
| 8 | 6.225 | 3.33117E-03 | -7.5299E-05 | 7.63477E-05 | -7.48006E-06 |
| 11 | 0 | 1.53327E-04 | -7.00482E-06 | 9.89857E-07 | -4.16068E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.68 | mm | 0.00672 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 13.5 | mm | 0.054 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.68 | mm | 0.00675 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 24 | mm | 0.096 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.68 | mm | 0.012 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 2.07309),
  `bf_2` (calculated 2.0699), `bf_3` (calculated 2.0881). The patent means something else, or the
  number was misread.
- **Corrected misprint:** the aspheric term A8 of surface 1 is -2.88882E-07, not 2.88882E-07; the
  sign is wrong in the patent. Traced with TrueRay, the light spots from the middle to the edge of
  the field are now at position 1 3, 5.5, 6.6, 11; at position 2 2.7, 5, 5.7, 13; at position 3 2,
  4.1, 4.6, 47 micrometers (rms radius); with the printed value they are 3, 63, no light, no light;
  2.7, 3.7, 4.2, 21; 3.5, 4.5, 5.2, 46. No other single wrong digit, sign or power of ten in the
  table does as well, and the printed focal lengths don't depend on this value.
