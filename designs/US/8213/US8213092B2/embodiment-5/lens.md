# Zoom lens, 8 elements, 4.63 to 34.8 mm, f/2.24 to 7

- lens: US8213092B2/embodiment-5
- source: US8213092B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.63 to 34.8
- f_number: 2.24 to 7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 8 elements and 4 aspheric surfaces. The focal length is 4.63 to 34.8 mm
at f/2.24 to 7. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.63 | 2.24 | not given | 30.33 | 1.28 | 4.09 | 3.55 |
| 2 | 18.8 | 4.34 | not given | 4.83 | 7.75 | 12.29 | 5.1 |
| 3 | 34.8 | 7 | not given | 1.74 | 11.1 | 27.74 | 2.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -153.671 | 1.3 | 1.84862 / 40 | element 1, asphere |
| 2 | 7.346 | 2.71 | air | asphere |
| 3 | 12.755 | 2 | 1.94595 / 18 | element 2 |
| 4 | 24.318 | d4 | air |  |
| 5 | infinity | -0.6 | air | stop |
| 6 | 9.266 | 2.5 | 1.76414 / 49 | element 3, asphere |
| 7 | 173.548 | 0.38 | air | asphere |
| 8 | 8.427 | 2 | 1.804 / 46.6 | element 4 |
| 9 | -27.461 | 0.6 | 2.0033 / 28.3 | element 5 |
| 10 | 5.951 | 1.3 | air |  |
| 11 | 31.778 | 1.5 | 1.744 / 44.8 | element 6 |
| 12 | -24.032 | 0 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | -12.016 | 0.65 | 1.70154 / 41.2 | element 7 |
| 15 | -14.329 | -0.25 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | 30.345 | 1.65 | 1.60311 / 60.6 | element 8 |
| 18 | -64.644 | d18 | air |  |
| 19 | infinity | 1.3 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.64 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 202.548 | 3.42716E-05 | -3.35143E-07 | 4.20559E-09 | -9.5527E-12 |
| 2 | -1.47758 | 3.24817E-04 | -6.25951E-07 | 7.04855E-09 | 1.0212E-10 |
| 6 | 0.224452 | -7.39348E-05 | -5.04601E-07 | 2.72153E-08 | 3.30535E-09 |
| 7 | -106.849 | 5.38265E-05 | 3.80638E-07 | 1.10839E-07 | 3.07414E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.64 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 18.8 | mm | 0.0752 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.64 | mm | 0.0094 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 34.8 | mm | 0.139 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.64 | mm | 0.0174 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_2`
  (calculated 0.624442), `bf_3` (calculated 0.617475). The patent means something else, or the
  number was misread.
