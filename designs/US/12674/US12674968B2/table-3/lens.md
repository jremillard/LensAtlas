# Camera lens, 8 elements, 11.5 to 27.5 mm, f/2.8 to 5

- lens: US12674968B2/table-3
- source: US12674968B2
- example: Table 3, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 11.5 to 27.5
- f_number: 2.8 to 5
- half_field_deg: 14.1 to 5.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SAMSUNG ELECTRONICS CO., LTD. from the patent "Lens assembly and electronic device
including the same". It has 8 elements and 10 aspheric surfaces. The focal length is 11.5 to 27.5 mm
at f/2.8 to 5, with a half field of 14.1 to 5.8 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d13 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 11.5 | 2.8 | 14.1 | 8.63 | 3.32 | 3.03 | 0.344158 |
| 2 | 27.5 | 5 | 5.8 | 0.85 | 2.4 | 11.73 | 0.326525 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.505 | 0.65 | 1.544 / 56.09 | element 1, asphere |
| 2 | 11.926 | 0.1 | air | asphere |
| 3 | 11.015 | 0.88 | 1.847 / 23.78 | element 2 |
| 4 | 17.412 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 7.258 | 1.65 | 1.497 / 81.61 | element 3 |
| 7 | -56.084 | 0.1 | air |  |
| 8 | 11.009 | 1.27 | 1.544 / 56.09 | element 4, asphere |
| 9 | 83.793 | 2.2 | air | asphere |
| 10 | -70.326 | 0.69 | 1.847 / 23.78 | element 5 |
| 11 | 8.932 | 0.19 | air |  |
| 12 | 9.847 | 2 | 1.535 / 55.71 | element 6, asphere |
| 13 | -10.575 | d13 | air | asphere |
| 14 | -13.457 | 2 | 1.65 / 21.52 | element 7, asphere |
| 15 | -5.548 | 0.45 | air | asphere |
| 16 | -4.025 | 0.6 | 1.5348 / 55.71 | element 8, asphere |
| 17 | 58.649 | d17 | air | asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.9544 | -7.8902E-05 | 1.5754E-05 | -4.1614E-07 | 0 | 0 | 0 |
| 2 | -0.7555 | -7.9435E-05 | 1.6046E-05 | -4.3945E-07 | 0 | 0 | 0 |
| 8 | 0 | -4.8431E-04 | -1.204E-05 | -2.2191E-07 | 0 | 0 | 0 |
| 9 | 3.686 | -1.0319E-04 | -6.6445E-06 | 0 | 0 | 0 | 0 |
| 12 | -1.0455 | 2.9927E-05 | -1.0307E-06 | 6.7568E-06 | 0 | 0 | 0 |
| 13 | 0.1904 | 7.0344E-04 | -6.3825E-06 | 7.6152E-06 | 0 | 0 | 0 |
| 14 | -17.9233 | 2.5715E-03 | -7.2224E-05 | 4.5466E-06 | 4.4278E-08 | 0 | 0 |
| 15 | -11.4508 | -3.489E-04 | -5.4128E-04 | 3.996E-05 | 2.2304E-06 | 0 | 0 |
| 16 | -14.0815 | -2.2108E-02 | 3.18E-03 | -7.0013E-04 | 1.3569E-04 | -9.543E-06 | 0 |
| 17 | -51.4387 | -4.2122E-03 | -1.9921E-03 | 1.2032E-03 | -3.0175E-04 | 4.1487E-05 | -2.3612E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.5 | mm | 0.046 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 27.5 | mm | 0.11 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent gives the field of view as a full angle: 28.2 to 11.6 degrees. As half angles the rays
  would not fit the printed effective radii.
- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated 11.2048), `f_2`
  (calculated 26.6768). The text prints "about 11.5-27.5 mm" for this lens and 11.2 to 26.7 mm for
  the next one. The focal lengths of the single elements in the table agree.
