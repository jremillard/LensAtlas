# Zoom lens, 12 elements, 1 to 3.353 mm, f/1.85 to 2.82

- lens: US11215790B2/example-6
- source: US11215790B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3.353
- f_number: 1.85 to 2.82
- half_field_deg: 42.68 to 14.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 12 elements and 6 aspheric surfaces. The focal length is 1 to
3.353 mm at f/1.85 to 2.82, with a half field of 42.68 to 14.54 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.84511 | 42.6767 | 0.0459 | 1.9704 | 0.2358 | 0.5277 | 0.2535 |
| 2 | 1.89724 | 2.55007 | 25.8064 | 0.5102 | 0.8173 | 0.766 | 0.75 | 0.1168 |
| 3 | 3.35295 | 2.81632 | 14.5399 | 1.5361 | 0.2755 | 1.0747 | 0.7653 | 0.1833 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.2901 | 0.0882 | 1.94595 / 17.98 | element 1 |
| 2 | 2.6402 | 0.3916 | 1.72916 / 54.61 | element 2 |
| 3 | 21.1939 | d3 | air |  |
| 4 | 15.4456 | 0.0882 | 1.77377 / 47.18 | element 3, asphere |
| 5 | 0.9837 | 0.5681 | air | asphere |
| 6 | -2.2701 | 0.0552 | 1.6968 / 55.52 | element 4 |
| 7 | 7.0401 | 0.0165 | air |  |
| 8 | 2.6497 | 0.182 | 2.00272 / 19.32 | element 5 |
| 9 | 14.405 | d9 | air |  |
| 10 | infinity | 0.1103 | air | stop |
| 11 | 1.5449 | 0.342 | 1.7433 / 49.32 | element 6, asphere |
| 12 | -28.5524 | 0.2482 | air | asphere |
| 13 | 1.6489 | 0.0662 | 1.78472 / 25.64 | element 7 |
| 14 | 1.2161 | 0.1103 | air |  |
| 15 | 2.5754 | 0.0662 | 1.84666 / 23.8 | element 8 |
| 16 | 1.1765 | 0.4081 | 1.59319 / 67.9 | element 9 |
| 17 | -2.1185 | 0.1324 | air |  |
| 18 | infinity | d18 | air |  |
| 19 | 11.1739 | 0.0552 | 1.58313 / 59.44 | element 10 |
| 20 | 1.4562 | d20 | air | asphere |
| 21 | 4.519 | 0.342 | 1.7725 / 49.49 | element 11, asphere |
| 22 | -4.4457 | d22 | air |  |
| 23 | 3.356 | 0.0882 | 1.62299 / 58.12 | element 12 |
| 24 | 2.857 | 0.3329 | air |  |
| 25 | infinity | 0.0518 | 1.5168 / 63.88 |  |
| 26 | infinity | 0.1448 | air |  |
| 27 | infinity | 0.0772 | 1.5168 / 63.88 |  |
| 28 | infinity | 0.1412 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 3.9922E-03 | -4.414E-03 | 5.9089E-04 | 0 |
| 5 | 0 | -5.858E-03 | -1.7876E-02 | 4.1541E-02 | -7.9696E-02 |
| 11 | 0 | -1.4027E-02 | 8.6442E-03 | 0 | 0 |
| 12 | 0 | 5.7779E-02 | 7.7172E-03 | 0 | 0 |
| 20 | 0 | 7.6285E-02 | -3.2205E-02 | -2.3999E-02 | 0 |
| 21 | 0 | 2.5897E-02 | 6.1646E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.6245 | mm | 0.006 | printed | lens table of Example 6 in text.md |
| ih_1 | image height of the chief ray, magnitude | 42.6767 deg, position 1 | 0.767 | mm | 0.0153 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 1.89724 | mm | 0.00759 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 0.4778 | mm | 0.006 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 3.35295 | mm | 0.0134 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 0.5543 | mm | 0.006 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 0.703979),
  `bf_2` (calculated 0.704027), `bf_3` (calculated 0.704253). The patent means something else, or
  the number was misread.
