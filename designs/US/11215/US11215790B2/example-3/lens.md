# Zoom lens, 12 elements, 1 to 3.366 mm, f/1.88 to 2.88

- lens: US11215790B2/example-3
- source: US11215790B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3.366
- f_number: 1.88 to 2.88
- half_field_deg: 43.17 to 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 12 elements and 7 aspheric surfaces. The focal length is 1 to
3.366 mm at f/1.88 to 2.88, with a half field of 43.17 to 14.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.88356 | 43.1668 | 0.0442 | 1.8532 | 0.2209 | 0.5383 | 0.7124 |
| 2 | 1.8914 | 2.89577 | 25.9698 | 0.5122 | 0.7122 | 0.7684 | 0.7 | 0.5893 |
| 3 | 3.36583 | 2.88494 | 14.6971 | 1.5303 | 0.1802 | 0.9886 | 0.8178 | 0.7259 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.262 | 0.0773 | 1.94595 / 17.98 | element 1 |
| 2 | 2.6152 | 0.4004 | 1.72916 / 54.61 | element 2 |
| 3 | 19.259 | d3 | air |  |
| 4 | 9.3069 | 0.0884 | 1.77377 / 47.18 | element 3, asphere |
| 5 | 0.954 | 0.5578 | air | asphere |
| 6 | -2.573 | 0.0552 | 1.72916 / 54.61 | element 4 |
| 7 | 8.1048 | 0.0166 | air |  |
| 8 | 2.3225 | 0.1822 | 1.94595 / 17.98 | element 5 |
| 9 | 7.9296 | d9 | air |  |
| 10 | infinity | 0.2209 | air | stop |
| 11 | 1.4456 | 0.3313 | 1.7433 / 49.32 | element 6, asphere |
| 12 | -10.45 | 0.0387 | air | asphere |
| 13 | 1.5349 | 0.2761 | 1.497 / 81.73 | element 7 |
| 14 | -18.3425 | 0.0663 | 1.6727 / 32.19 | element 8 |
| 15 | 1.0028 | 0.1546 | air |  |
| 16 | 3.2294 | 0.0552 | 1.86074 / 23.08 | element 9 |
| 17 | 1.5988 | 0.2761 | 1.6968 / 55.52 | element 10 |
| 18 | -2.4672 | 0 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 25.8254 | 0.0552 | 1.58913 / 61.24 | element 11, asphere |
| 21 | 1.7391 | d21 | air | asphere |
| 22 | 3.7316 | 0.3313 | 1.6935 / 53.22 | element 12, asphere |
| 23 | -4.7609 | d23 | air |  |
| 24 | infinity | 0.0519 | 1.5168 / 63.88 |  |
| 25 | infinity | 0.0898 | air |  |
| 26 | infinity | 0.0773 | 1.5168 / 63.88 |  |
| 27 | infinity | 0.141 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -5.2858E-03 | -1.76E-02 | 1.825E-02 | -5.7364E-03 |
| 5 | 0 | -1.2357E-02 | -1.8167E-02 | -6.4645E-02 | 2.4629E-02 |
| 11 | 0 | -2.8836E-02 | 1.2255E-02 | 4.1574E-03 | 0 |
| 12 | 0 | 3.7458E-02 | 1.8284E-02 | 0 | 0 |
| 20 | 0 | -5.2731E-02 | 1.4672E-01 | 0 | 0 |
| 21 | 0 | 8.6032E-03 | 9.3057E-02 | -1.9129E-02 | 0 |
| 22 | 0 | 2.139E-02 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.0284 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 43.1668 deg, position 1 | 0.767 | mm | 0.0153 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 1.8914 | mm | 0.00757 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 0.9052 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 3.36583 | mm | 0.0135 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.0419 | mm | 0.006 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
