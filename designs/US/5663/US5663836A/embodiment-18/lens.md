# Zoom lens, 6 elements, 35 to 70 mm, f/4.6 to 6.66

- lens: US5663836A/embodiment-18
- source: US5663836A
- example: Embodiment 18, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35 to 70
- f_number: 4.6 to 6.66
- half_field_deg: 31.68 to 17.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system comprising two
lens units". It has 6 elements and 3 aspheric surfaces. The focal length is 35 to 70 mm at f/4.6 to
6.66, with a half field of 31.68 to 17.15 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 |
|---|---|---|---|---|---|
| 1 | 35 | 4.6 | 31.68 | 30.459 | 38.171762 |
| 2 | 49.5 | 5.45 | 23.575 | 14.417 | 47.96688 |
| 3 | 70 | 6.66 | 17.15 | 3.078 | 61.813683 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 160.745 | 1.8 | 1.788 / 47.38 | element 1 |
| 2 | 20.24 | 8 | air | asphere |
| 3 | 29.701 | 4.5 | 1.78472 / 25.68 | element 2 |
| 4 | 54.092 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 17.689 | 5.85 | 1.62041 / 60.27 | element 3, asphere |
| 7 | -35.891 | 1.8 | 1.76182 / 26.55 | element 4 |
| 8 | 134.783 | 3.12 | air |  |
| 9 | 62.703 | 7.87 | 1.60323 / 42.32 | element 5 |
| 10 | -174.829 | 4.43 | air |  |
| 11 | -26.45 | 1.8 | 1.72916 / 54.68 | element 6, asphere |
| 12 | -85.963 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.1801 | -2.2312E-06 | 2.8316E-09 | -3.4474E-11 | 0 |
| 6 | 0 | -2.9867E-06 | 8.8538E-09 | -2.689E-10 | 2.519E-12 |
| 11 | 0 | -5.4593E-05 | -2.1302E-07 | -1.8024E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | lens table of Embodiment 18 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.2 | mm | 0.153 | printed | lens table of Embodiment 18 in text.md |
| ih_1 | image height of the chief ray, magnitude | 31.68 deg, position 1 | 6.748 | mm | 0.135 | printed | lens table of Embodiment 18 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Embodiment 18 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Embodiment 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 20.8548). The
  patent means something else, or the number was misread.
