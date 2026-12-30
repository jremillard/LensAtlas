# Zoom lens for video cameras, 13 elements, 1 to 7.81 mm, f/2.85 to 2.87

- lens: US6414800B1/example-4
- source: US6414800B1
- example: Numerical example 4, in text.md
- type: zoom lens for video cameras
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.81
- f_number: 2.85 to 2.87
- half_field_deg: 29.95 to 4.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for video cameras by Canon Kabushiki Kaisha from the patent "Variable magnification
optical system and camera having the same". It has 13 elements and 2 aspheric surfaces. The focal
length is 1 to 7.81 mm at f/2.85 to 2.87, with a half field of 29.95 to 4.2 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.85 | 29.95 | 0.16 | 3.18 | 1.02 | 1.328413 |
| 2 | 4.23 | not given | not given | 2.42 | 0.91 | 0.35 | 2.007536 |
| 3 | 7.81 | 2.87 | 4.2 | 3.06 | 0.28 | 0.69 | 1.665898 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.269 | 0.24 | 1.84666 / 23.5 | element 1 |
| 2 | 3.967 | 1.05 | 1.496999 / 81.5 | element 2 |
| 3 | -106.696 | 0.03 | air |  |
| 4 | 3.797 | 0.6 | 1.696797 / 55.5 | element 3 |
| 5 | 12.202 | d5 | air |  |
| 6 | 10.149 | 0.14 | 1.804 / 46.6 | element 4 |
| 7 | 0.995 | 0.56 | air |  |
| 8 | -3.724 | 0.12 | 1.696797 / 55.5 | element 5 |
| 9 | 4.36 | 0.09 | air |  |
| 10 | 1.916 | 0.37 | 1.84666 / 23.8 | element 6 |
| 11 | -26.443 | 0.11 | 1.772499 / 49.6 | element 7 |
| 12 | 3.515 | d12 | air |  |
| 13 | infinity | 0.26 | air | stop |
| 14 | 2.87 | 0.34 | 1.583126 / 59.4 | element 8, asphere |
| 15 | 22.034 | 0.17 | air |  |
| 16 | 4.725 | 0.12 | 1.84666 / 23.8 | element 9 |
| 17 | 3.25 | 0.09 | air |  |
| 18 | 12.489 | 0.26 | 1.48749 / 70.2 | element 10 |
| 19 | -4.205 | 0.25 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | 4.536 | 0.38 | 1.48749 / 70.2 | element 11 |
| 22 | -2.055 | 0.1 | 1.84666 / 23.8 | element 12 |
| 23 | -5.112 | 0.1 | air |  |
| 24 | -63.454 | 0.31 | 1.583126 / 59.4 | element 13 |
| 25 | -2.873 | 0.71 | air | asphere |
| 26 | infinity | 0.69 | 1.51633 / 64.1 | glass block |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -5.57572 | 1.5201E-02 | -6.61741E-03 | 8.22409E-03 | -1.32171E-02 |
| 25 | -3.03297 | 0 | 1.94316E-02 | -8.23349E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical example 4, in text.md |
| f_2 | focal length | position 2 | 4.23 | mm | 0.0169 | printed | Numerical example 4, in text.md |
| f_3 | focal length | position 3 | 7.81 | mm | 0.0312 | printed | Numerical example 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales the lens to a focal length of 1 at the wide end. The lengths are relative, not
  mm.
- **Misprint corrected:** radius of surface 25 from 2.873 to -2.873. As printed, no focal length
  comes out and the image does not stay in one place.
- **Doubtful values:** the aspheric terms of surface 25. The rays at f/2.85 miss each other by 0.03
  of the shortest focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
