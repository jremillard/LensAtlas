# Zoom lens, 10 elements, 5.891 to 58.882 mm, f/2.8 to 3.42

- lens: US6587281B2/embodiment-2
- source: US6587281B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.891 to 58.882
- f_number: 2.8 to 3.42
- half_field_deg: 30.43 to 3.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom image pickup optical system". It has
10 elements and 3 aspheric surfaces. The focal length is 5.891 to 58.882 mm at f/2.8 to 3.42, with a
half field of 30.43 to 3.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.891 | 2.8 | 30.43 | 0.8 | 24.42 | 4.66 | 2.8 | 5.5 |
| 2 | 17.246 | 3.24 | not given | 13.32 | 11.82 | 2.02 | 3.43 | 7.59 |
| 3 | 58.882 | 3.42 | 3.2 | 23.4 | 2.2 | 0.8 | 9.01 | 2.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.655 | 1.42 | 1.84666 / 23.78 | element 1 |
| 2 | 28.687 | 6.19 | 1.48749 / 70.23 | element 2 |
| 3 | -966.11 | 0.1 | air |  |
| 4 | 26.324 | 3.69 | 1.6968 / 55.53 | element 3 |
| 5 | 84.556 | d5 | air |  |
| 6 | 72.929 | 0.95 | 1.834 / 37.16 | element 4 |
| 7 | 8.106 | 4.47 | air |  |
| 8 | -46.407 | 0.85 | 1.48749 / 70.23 | element 5 |
| 9 | 9.278 | 3.1 | 1.84666 / 23.78 | element 6 |
| 10 | 24.745 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 11.739 | 2 | 1.6935 / 53.2 | element 7, asphere |
| 13 | -103.859 | 0.1 | air |  |
| 14 | 6.828 | 3.67 | 1.53172 / 48.84 | element 8 |
| 15 | -360.72 | 0.85 | 1.84666 / 23.78 | element 9 |
| 16 | 5.018 | d16 | air |  |
| 17 | 15.189 | 2.5 | 1.6935 / 53.2 | element 10, asphere |
| 18 | -21.08 | d18 | air | asphere |
| 19 | infinity | 3.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 2.4 | -2.38254E-04 | -1.67265E-06 | -1.31762E-07 |
| 17 | 0 | -3.90906E-04 | -1.79722E-05 | 2.3982E-07 |
| 18 | 8.917 | -2.69983E-04 | -2.00008E-05 | 4.52634E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.891 | mm | 0.0236 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 17.246 | mm | 0.069 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 58.882 | mm | 0.236 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 58.631). The
  patent means something else, or the number was misread.
