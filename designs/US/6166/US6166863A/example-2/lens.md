# Zoom lens, 16 elements, 28.8 to 194 mm, f/2.9

- lens: US6166863A/example-2
- source: US6166863A
- example: Example 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.8 to 194
- f_number: 2.9
- half_field_deg: 37.7 to 6.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens optical system". It has 16 elements and
2 aspheric surfaces. The focal length is 28.8 to 194 mm at f/2.9, with a half field of 37.7 to 6.12
degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d20 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 2.9 | 37.705 | 1.5 | 4.7922 | 50.0388 | 31.0173 | 3.4633 | 37.99853 |
| 2 | 70 | 2.9 | 16.525 | 23.8936 | 6.9315 | 21.8953 | 11.5624 | 4.3268 | 60.511042 |
| 3 | 140 | 2.9 | 8.44 | 43.5476 | 8.4315 | 9.3535 | 4.5146 | 4.8912 | 65.965948 |
| 4 | 194 | 2.9 | 6.12 | 49.429 | 11.5431 | 1.75 | 1.4 | 4.1799 | 70.945859 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 190.415 | 1.5 | 1.84666 / 23.83 | element 1 |
| 2 | 85.9379 | 1 | air |  |
| 3 | 84.7483 | 9.8 | 1.62041 / 60.35 | element 2 |
| 4 | -423.7788 | 0.1 | air |  |
| 5 | 69.0744 | 6 | 1.6968 / 55.48 | element 3 |
| 6 | 171.7412 | d6 | air |  |
| 7 | 393.1037 | 1.2 | 1.81474 / 37.03 | element 4, asphere |
| 8 | 31.5103 | 7.75 | air |  |
| 9 | -160.2839 | 0.9 | 1.835 / 42.97 | element 5 |
| 10 | 46.1305 | 5.35 | 1.84666 / 23.83 | element 6 |
| 11 | -163.118 | d11 | air |  |
| 12 | -51.0866 | 1 | 1.65844 / 50.84 | element 7 |
| 13 | 44.3577 | 3.55 | 1.84666 / 23.83 | element 8 |
| 14 | 167.0177 | d14 | air |  |
| 15 | infinity | 0.7 | air | stop |
| 16 | 65.6168 | 4.1 | 1.49782 / 82.52 | element 9 |
| 17 | -371.0737 | 0.1 | air |  |
| 18 | 66.7445 | 6.85 | 1.49782 / 82.52 | element 10 |
| 19 | -57.3842 | 1 | 1.835 / 42.97 | element 11 |
| 20 | -904.8357 | d20 | air |  |
| 21 | 79.3307 | 3.35 | 1.7433 / 49.23 | element 12, asphere |
| 22 | -203.2664 | 9.9 | air |  |
| 23 | 86.2312 | 9.05 | 1.49782 / 82.52 | element 13 |
| 24 | -40.8025 | 0.1 | air |  |
| 25 | 254.6695 | 1 | 1.80518 / 25.46 | element 14 |
| 26 | 29.2625 | 7.05 | air |  |
| 27 | 106.5051 | 3.4 | 1.84666 / 23.83 | element 15 |
| 28 | -162.0625 | d28 | air |  |
| 29 | -46.2971 | 1 | 1.835 / 42.97 | element 16 |
| 30 | -86.4862 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 10 | 7.64647E-07 | -5.49504E-10 | 2.33357E-13 | 1.04457E-16 |
| 21 | 1.2669 | -5.18E-06 | -2.51053E-09 | -9.16437E-13 | -5.29344E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.9997 | mm | 0.152 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 59.9569 | mm | 0.24 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 140 | mm | 0.56 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.9685 | mm | 0.264 | printed | lens table of Example 2 in text.md |
| f_4 | focal length | position 4 | 194 | mm | 0.776 | printed | lens table of Example 2 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 70.9484 | mm | 0.284 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 60.511). The
  patent means something else, or the number was misread.
- Corrected on 2026-12-30: the thickness of surface 10 is 5.35; the patent prints 5.359. US6055114A
  prints the same lens with 5.35. Only then does the printed back focus 37.9997 come out to its last
  digit.
