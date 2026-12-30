# Zoom lens for video cameras, 13 elements, 1 to 8 mm, f/2.82 to 2.83

- lens: US6414800B1/example-6
- source: US6414800B1
- example: Numerical example 6, in text.md
- type: zoom lens for video cameras
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 8
- f_number: 2.82 to 2.83
- half_field_deg: 29.5 to 4.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for video cameras by Canon Kabushiki Kaisha from the patent "Variable magnification
optical system and camera having the same". It has 13 elements and 2 aspheric surfaces. The focal
length is 1 to 8 mm at f/2.82 to 2.83, with a half field of 29.5 to 4.05 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.82 | 29.5 | 0.14 | 3.05 | 1.27 | 1.424817 |
| 2 | 4.28 | not given | not given | 2.31 | 0.88 | 0.52 | 2.172388 |
| 3 | 8 | 2.83 | 4.05 | 2.92 | 0.27 | 0.76 | 1.920602 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.06 | 0.29 | 1.84666 / 23.8 | element 1 |
| 2 | 4.392 | 1.15 | 1.603112 / 60.6 | element 2 |
| 3 | -97.964 | 0.03 | air |  |
| 4 | 3.844 | 0.68 | 1.696797 / 55.5 | element 3 |
| 5 | 10.851 | d5 | air |  |
| 6 | 4.503 | 0.14 | 1.806098 / 40.9 | element 4 |
| 7 | 1.151 | 0.73 | air |  |
| 8 | -2.412 | 0.13 | 1.701536 / 41.2 | element 5 |
| 9 | 10.092 | 0.07 | air |  |
| 10 | 1.846 | 0.51 | 1.84666 / 23.8 | element 6 |
| 11 | -5.031 | 0.05 | air |  |
| 12 | -2.572 | 0.1 | 1.772499 / 49.6 | element 7 |
| 13 | 2.756 | d13 | air |  |
| 14 | infinity | 0.34 | air | stop |
| 15 | 2.599 | 0.34 | 1.583126 / 59.4 | element 8, asphere |
| 16 | 22.473 | 0.17 | air |  |
| 17 | 8.886 | 0.12 | 1.846668 / 23.8 | element 9 |
| 18 | 4.469 | 0.08 | air |  |
| 19 | -21.463 | 0.29 | 1.48749 / 70.2 | element 10 |
| 20 | -3.041 | 0.34 | air |  |
| 21 | infinity | d21 | air |  |
| 22 | 3.143 | 0.51 | 1.48749 / 70.2 | element 11 |
| 23 | -1.816 | 0.12 | 1.84666 / 23.8 | element 12 |
| 24 | -3.287 | 0.08 | air |  |
| 25 | -17.142 | 0.25 | 1.583126 / 59.4 | element 13, asphere |
| 26 | -4.266 | 0.51 | air |  |
| 27 | infinity | 0.68 | 1.51633 / 64.2 | glass block |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0.39049 | -2.27386E-02 | -1.57114E-03 | 4.0605E-02 | -7.57345E-02 |
| 25 | -107.179 | -1.14345E-02 | 4.64051E-03 | -1.16339E-02 | 1.15046E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.0085 | printed | Numerical example 6, in text.md |
| f_2 | focal length | position 2 | 4.28 | mm | 0.0085 | printed | Numerical example 6, in text.md |
| f_3 | focal length | position 3 | 8 | mm | 0.0085 | printed | Numerical example 6, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales the lens to a focal length of 1 at the wide end. The lengths are relative, not
  mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
