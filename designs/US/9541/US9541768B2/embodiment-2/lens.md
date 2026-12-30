# Zoom lens, 9 elements, 16.5 to 48.5 mm, f/3.6 to 5.95

- lens: US9541768B2/embodiment-2
- source: US9541768B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.5 to 48.5
- f_number: 3.6 to 5.95
- half_field_deg: 43.57 to 16.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and electronic apparatus".
It has 9 elements and 7 aspheric surfaces. The focal length is 16.5 to 48.5 mm at f/3.6 to 5.95,
with a half field of 43.57 to 16.42 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 16.5 | 3.6 | 43.57 | 24.623 | 1.929 | 2.57 | 18.478 |
| 2 | 26.5 | 4.39 | 28.92 | 12.307 | 3.523 | 9.174 | 18.608 |
| 3 | 48.5 | 5.95 | 16.42 | 1.945 | 6.542 | 12.983 | 27.06 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.415 | 1 | 1.80401 / 46.57 | element 1 |
| 2 | 12.242 | 6.578 | air |  |
| 3 | -450 | 1.18 | 1.69012 / 52.9 | element 2, asphere |
| 4 | 48.882 | 0.272 | air | asphere |
| 5 | 25.802 | 2.12 | 1.84667 / 23.79 | element 3 |
| 6 | 54.936 | d6 | air |  |
| 7 | 12.665 | 3.43 | 1.58916 / 60.6 | element 4, asphere |
| 8 | -143.156 | 2.042 | air | asphere |
| 9 | infinity | 0.8 | air | stop |
| 10 | 48.945 | 0.6 | 1.72 / 43.68 | element 5 |
| 11 | 8.172 | 4.82 | 1.497 / 81.59 | element 6 |
| 12 | -27.745 | 0.8 | air |  |
| 13 | 26.012 | 1.67 | 1.48749 / 70.42 | element 7 |
| 14 | 126.119 | d14 | air |  |
| 15 | -94.289 | 1.2 | 1.7331 / 48.9 | element 8, asphere |
| 16 | 18.443 | d16 | air | asphere |
| 17 | -103.72 | 1.85 | 1.6935 / 53.19 | element 9 |
| 18 | -45.536 | d18 | air | asphere |
| 19 | infinity | 2 | 1.5168 / 64.21 |  |
| 20 | infinity | 0.558 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.82901E-05 | 5.59914E-07 | -2.49332E-09 | -1.69687E-12 |
| 4 | 0 | -4.15106E-05 | 4.63524E-07 | -2.3599E-09 | -8.10383E-12 |
| 7 | 0 | -2.85555E-05 | -4.14748E-07 | 1.45925E-08 | -2.67396E-10 |
| 8 | 0 | 3.82716E-05 | -1.7598E-07 | 8.03521E-09 | -2.19847E-10 |
| 15 | 0 | 3.94049E-04 | -1.40869E-05 | 3.15461E-07 | -3.54682E-09 |
| 16 | 0 | 4.79138E-04 | -1.4256E-05 | 3.19587E-07 | -3.80219E-09 |
| 18 | 0 | -1.86196E-05 | -3.619E-08 | -1.3776E-10 | 5.71478E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.5 | mm | 0.066 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 20.355 | mm | 0.0814 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 26.5 | mm | 0.106 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 20.485 | mm | 0.0819 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 28.937 | mm | 0.116 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 20.4585). The
  printed values are the sum of the last printed spaces, that is, the place of the image plane; the
  paraxial focus lies about 0.1 mm behind it, as usual for a best-focus image plane.
