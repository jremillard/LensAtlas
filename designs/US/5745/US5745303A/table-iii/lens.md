# Zoom lens, 2 elements, 24 to 32 mm, f/9.6 to 11.04

- lens: US5745303A/table-iii
- source: US5745303A
- example: Table III, in text.md
- type: zoom lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24 to 32
- f_number: 9.6 to 11.04
- half_field_deg: 42.05 to 34.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens system". It has 2 elements
and 2 aspheric surfaces. The focal length is 24 to 32 mm at f/9.6 to 11.04, with a half field of
42.05 to 34.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image: a sphere with the radius -100, its vertex at the paraxial focus, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d4 |
|---|---|---|---|---|---|
| 1 | 24 | 9.6 | 42.05 | 5.648 | 22.260108 |
| 2 | 37.62 | 11.08 | 38.05 | 3.473 | 24.149663 |
| 3 | 32 | 11.04 | 34.05 | 1.5 | 26.435054 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.264 | 1.5 | 1.5384 / 40.3 | element 1 |
| 2 | 10.931 | d2 | air |  |
| 3 | 5.121 | 5.049 | 1.49116 / 57.6 | element 2, asphere |
| 4 | 12.494 | d4 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.32359 | -2.6079E-04 | 9.5112E-05 | -7.0614E-06 | 2.3781E-07 |
| 4 | -24.9631 | 1.8703E-03 | 1.5829E-04 | -1.5891E-05 | 3.7146E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24 | mm | 0.096 | printed | lens table of Table III in text.md |
| f_3 | focal length | position 3 | 32 | mm | 0.128 | printed | lens table of Table III in text.md |
| f_2 | focal length | position 2 | 37.62 | mm | 0.15 | printed | lens table of Table III in text.md |
| bf_1 | paraxial focus from the last surface with power | position 1 | 22.27 | mm | 0.0891 | printed | lens table of Table III in text.md |
| bf_2 | paraxial focus from the last surface with power | position 2 | 24.16 | mm | 0.0966 | printed | lens table of Table III in text.md |
| bf_3 | paraxial focus from the last surface with power | position 3 | 26.44 | mm | 0.106 | printed | lens table of Table III in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent says that the stop is approximately 0.7 mm behind surface 4.
- The focal length of position 2 is a misprint in the patent, 37.62 for about 27.62.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 27.6125). The
  patent means something else, or the number was misread.
- The film is curved: the text gives the image surface a radius of approximately -100 mm. With it
  the light at 0.9 of the field of the wide-angle end is spread over 0.04 mm instead of 0.17 mm on a
  flat film, and the picture reaches 21.6 to 21.8 mm at both ends, the half diagonal of the printed
  frame (43.267 mm).
