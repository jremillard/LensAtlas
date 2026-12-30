# Zoom lens, 6 elements, 5.97 to 11.37 mm, f/2.93 to 4.22

- lens: US6809878B2/table-2
- source: US6809878B2
- example: Table 2 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.97 to 11.37
- f_number: 2.93 to 4.22
- half_field_deg: 30.15 to 16.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nidec Copal Corporation from the patent "Zoom lens". It has 6 elements and 4 aspheric
surfaces. The focal length is 5.97 to 11.37 mm at f/2.93 to 4.22. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 5.97 | 2.93 | 30.15 | 13.617 | 4.424 | 1.206 | 1 |
| 2 | 8.7 | 3.54 | 20.9 | 8.688 | 6.973 | 1.406 | 1 |
| 3 | 11.37 | 4.22 | 16.05 | 6.544 | 9.921 | 1.206 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.519 | 2 | 1.84666 / 23.8 | element 1 |
| 2 | -34.975 | 0.7 | 1.7433 / 49.2 | element 2 |
| 3 | 8.239 | d3 | air |  |
| 4 | infinity | 0.6 | air | stop |
| 5 | 45.508 | 1.5 | 1.60602 / 57.4 | element 3, asphere |
| 6 | -11.062 | 0.2 | air | asphere |
| 7 | 5.36 | 2.65 | 1.834 / 37.3 | element 4 |
| 8 | -5.36 | 1 | 1.76182 / 26.6 | element 5 |
| 9 | 3.277 | d9 | air |  |
| 10 | 17.7 | 2.25 | 1.60602 / 57.4 | element 6, asphere |
| 11 | -11.366 | d11 | air | asphere |
| 12 | infinity | 1.7 | 1.5168 / 64.2 | plane plate |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -16.548849 | -3.07922E-04 | 9.37136E-06 | -1.50174E-06 | 1.042677E-07 |
| 6 | -3.713252 | -2.450954E-04 | 9.50207E-06 | 1.6916E-07 | 1.01099E-07 |
| 10 | 0.049786 | -6.14629E-04 | 1.08338E-05 | -3.21961E-07 | -1.08245E-07 |
| 11 | -1.593289 | -3.97357E-04 | 1.01289E-05 | -8.08107E-07 | -5.73008E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 8.7 | mm | 0.0348 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 11.37 | mm | 0.0455 | printed | Table 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.006 | printed | Table 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.006 | printed | Table 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.006 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: radius 2 is printed -31.975 and taken as -34.975. The first group then has the
  printed focal length of -13.968 (-14.023 with the printed radius), the focal lengths are as
  printed and the image lies 1.00 behind the plate at all three positions, as printed (0.99, 0.98
  and 0.97 before). The second embodiment has -34.975 at the same place.
- Field: the field angles 60.3, 41.8 and 32.1 degrees and the group focal lengths are printed in
  Table 1, which belongs to the same embodiment.
- The table was read by an AI from the text of the patent and traced before it was taken.
