# Camera lens, 7 elements, 1.389 mm, f/2.88

- lens: US9958651B2/embodiment-2
- source: US9958651B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.389
- f_number: 2.88
- half_field_deg: 21
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Panoramic lens assembly". It
has 7 elements and 4 aspheric surfaces. The focal length is 1.389 mm at f/2.88, with a half field of
21 degrees.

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
- Half field: 21.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.572 | 0.921 | 1.79 / 45 | element 1 |
| 2 | 5.216 | 3.351 | air |  |
| 3 | 74.944 | 0.9 | 1.72 / 44.9 | element 2, asphere |
| 4 | 3.087 | 2.109 | air | asphere |
| 5 | infinity | 3.23 | 1.82 / 24.2 |  |
| 6 | infinity | 3.23 | 1.82 / 24.2 |  |
| 7 | infinity | 0.3 | air |  |
| 8 | 33.066 | 1.643 | 1.5 / 65 | element 3 |
| 9 | -5.641 | 4.029 | air |  |
| 10 | infinity | 0.586 | air | stop |
| 11 | 5.85 | 5.235 | 1.82 / 46.6 | element 4 |
| 12 | -5.119 | 0.274 | air |  |
| 13 | -5.119 | 0.547 | 1.85 / 22 | element 5 |
| 14 | 2.899 | 1.847 | 1.81 / 46.6 | element 6 |
| 15 | -13.156 | 0.162 | air |  |
| 16 | 4.709 | 0.719 | 1.86 / 22 | element 7, asphere |
| 17 | 6.195 | 0.236 | air | asphere |
| 18 | infinity | 0.6 | 1.52 / 64.16 |  |
| 19 | infinity | 0.436 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -3.619E-04 | 6.185E-06 | 0 | 0 | 0 | 0 |
| 4 | -0.1727 | 7.8137E-04 | -6.159E-05 | 0 | 0 | 0 | 0 |
| 16 | -21.367 | 1.45E-02 | -5.774E-03 | 1.636E-04 | 9.822E-05 | -2.772E-05 | -1.204E-06 |
| 17 | 0 | -5.396E-03 | -1.85E-03 | -3.86E-04 | 1.373E-05 | 1.911E-05 | -2.231E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.389 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.39525). The
  patent means something else, or the number was misread.
