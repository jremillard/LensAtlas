# Zoom lens for video cameras, 11 elements, 3.6 to 80.71 mm, f/1.65 to 3.6

- lens: US6476977B1/example-3
- source: US6476977B1
- example: Numerical example 3, in text.md
- type: zoom lens for video cameras
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.6 to 80.71
- f_number: 1.65 to 3.6
- half_field_deg: 28.4 to 1.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for video cameras by Canon Kabushiki Kaisha from the patent "Zoom lens and optical
apparatus". It has 11 elements and 2 aspheric surfaces. The focal length is 3.6 to 80.71 mm at
f/1.65 to 3.6, with a half field of 28.4 to 1.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 3.6 | 1.65 | 28.4 | 0.7 | 20.25 | 9.38 | 3.24836 |
| 2 | 13.52 | not given | not given | 12.01 | 8.94 | 4.63 | 7.999732 |
| 3 | 80.71 | 3.6 | 1.6 | 19.24 | 1.71 | 11.08 | 1.538191 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.059 | 1.1 | 1.84666 / 23.9 | element 1 |
| 2 | 20.318 | 4.9 | 1.696797 / 55.5 | element 2 |
| 3 | 1136.271 | 0.15 | air |  |
| 4 | 20.78 | 2.6 | 1.772499 / 49.6 | element 3 |
| 5 | 52.098 | d5 | air |  |
| 6 | 19.891 | 0.7 | 1.882997 / 40.8 | element 4 |
| 7 | 4.609 | 2.87 | air |  |
| 8 | -13.845 | 0.6 | 1.834807 / 42.7 | element 5 |
| 9 | 26.613 | 0.18 | air |  |
| 10 | 8.844 | 2.6 | 1.84666 / 23.9 | element 6 |
| 11 | -13.814 | 0.21 | air |  |
| 12 | -9.521 | 0.6 | 1.804 / 46.6 | element 7 |
| 13 | 22.786 | d13 | air |  |
| 14 | infinity | 0.7 | air | stop |
| 15 | 8.453 | 3.8 | 1.583126 / 59.4 | element 8, asphere |
| 16 | -23.391 | 0.15 | air | asphere |
| 17 | 11.324 | 0.7 | 1.84666 / 23.9 | element 9 |
| 18 | 7.102 | d18 | air |  |
| 19 | 12.394 | 3 | 1.51633 / 64.1 | element 10 |
| 20 | -6.814 | 0.6 | 1.805181 / 25.4 | element 11 |
| 21 | -12.304 | 2.71 | air |  |
| 22 | infinity | 4 | 1.51633 / 64.2 | glass block |
| 23 | infinity | 0 | air |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -6.52138 | 1.21271E-03 | -4.2118E-05 | 1.11887E-06 | -1.54763E-08 |
| 16 | 5.27945 | 3.41134E-04 | -1.34825E-05 | 4.83845E-07 | -9.2598E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.6 | mm | 0.018 | printed | Numerical example 3, in text.md |
| f_2 | focal length | position 2 | 13.52 | mm | 0.018 | printed | Numerical example 3, in text.md |
| f_3 | focal length | position 3 | 80.71 | mm | 0.018 | printed | Numerical example 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Misprint corrected:** aspheric term D of surface 15 from 1.11887e-07 to 1.11887e-06. As printed,
  the axis rays at f/1.65 miss each other by 14 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
