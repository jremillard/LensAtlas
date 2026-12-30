# Zoom lens, 11 elements, 1 to 2.61 mm, f/1.89 to 2.88

- lens: US11002948B2/example-1
- source: US11002948B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.61
- f_number: 1.89 to 2.88
- half_field_deg: 50 to 23.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 11 elements and 6 aspheric surfaces. The focal length is 1 to
2.61 mm at f/1.89 to 2.88, with a half field of 50 to 23.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d8 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.89 | 50 | 3.1594 | 0.7246 | 0.2899 | 0.7175 |
| 2 | 1.58 | 2.33 | 37.4 | 1.5887 | 0.3623 | 0.524 | 1.2069 |
| 3 | 2.61 | 2.88 | 23.6 | 0.1739 | 0.3623 | 0.9707 | 1.8327 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.06231 | 0.2029 | 1.6935 / 53.2 | element 1 |
| 2 | 1.32964 | 1.28986 | air | asphere |
| 3 | -4.09644 | 0.13043 | 1.603 / 65.44 | element 2 |
| 4 | 4.31132 | 0.28986 | 1.7433 / 49.32 | element 3 |
| 5 | 10.89757 | 0.02899 | air | asphere |
| 6 | 4.69537 | 0.28986 | 2.000694 / 25.46 | element 4 |
| 7 | 16.21999 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 1.84139 | 0.57971 | 1.7433 / 49.32 | element 5, asphere |
| 10 | -5.51677 | 0.04252 | air | asphere |
| 11 | 6.14696 | 0.33333 | 1.497 / 81.73 | element 6 |
| 12 | -6.19888 | 0.10145 | 1.737999 / 32.26 | element 7 |
| 13 | 1.56595 | 0.40035 | air |  |
| 14 | 2.18069 | 0.10145 | 1.737999 / 32.26 | element 8 |
| 15 | 1.57953 | 0.52174 | 1.497103 / 81.56 | element 9 |
| 16 | -2.3018 | 0 | air | asphere |
| 17 | infinity | d17 | air |  |
| 18 | 147.76268 | 0.11594 | 1.7433 / 49.32 | element 10 |
| 19 | 2.31904 | d19 | air | asphere |
| 20 | 4.86194 | 0.50725 | 1.72916 / 54.61 | element 11 |
| 21 | -6.05784 | 0.61419 | air |  |
| 22 | infinity | 0.06812 | 1.5168 / 63.88 |  |
| 23 | infinity | 0.11783 | air |  |
| 24 | infinity | 0.10145 | 1.5168 / 63.88 |  |
| 25 | infinity | 0.1855 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.9848 | 2.41026E-02 | 3.15632E-03 | 4.82834E-04 | 4.15884E-04 |
| 5 | 0 | 4.51297E-03 | -3.19642E-04 | 1.91011E-04 | 0 |
| 9 | 0 | -1.21253E-02 | 9.19497E-04 | 2.78747E-05 | 0 |
| 10 | 0 | 2.78889E-02 | -1.9814E-03 | 5.40354E-04 | 0 |
| 16 | 0 | 9.1425E-03 | 1.01919E-02 | 0 | 0 |
| 19 | 0 | 3.02632E-02 | -1.86433E-02 | 2.49999E-02 | -1.56436E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power | position 1 | 1.08709 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 50.0 deg, position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 1.58 | mm | 0.00632 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface with power | position 2 | 1.08709 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 2.61 | mm | 0.0104 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface with power | position 3 | 1.08709 | mm | 0.006 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
