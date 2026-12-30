# Zoom lens, 13 elements, 29 to 100.96 mm, f/3.34 to 8.2

- lens: US5691851A/example-48
- source: US5691851A
- example: Example 48 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 100.96
- f_number: 3.34 to 8.2
- half_field_deg: 36.75 to 12.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements and 1 aspheric
surface. The focal length is 29 to 100.96 mm at f/3.34 to 8.2, with a half field of 36.75 to 12.1
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d12 | d18 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.34 | 36.75 | 9.49 | 1.8 | 2.54 | 12.49 | 6.772749 |
| 2 | 53.46 | not given | not given | 6.05 | 5.87 | 1.91 | 5.8 | 24.85078 |
| 3 | 100.96 | 8.2 | 12.1 | 3.05 | 10.42 | 0.36 | 0.9 | 56.29574 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -87.2 | 1.3 | 1.77249 / 49.6 | element 1 |
| 2 | 22.28 | 2.4 | air |  |
| 3 | 29.29 | 2.5 | 1.80518 / 25.4 | element 2 |
| 4 | 85.63 | d4 | air |  |
| 5 | 42.51 | 1 | 1.80518 / 25.4 | element 3 |
| 6 | 17.86 | 3.1 | 1.48749 / 70.2 | element 4 |
| 7 | -199.28 | 0.2 | air |  |
| 8 | 21.73 | 3 | 1.58312 / 59.4 | element 5 |
| 9 | -55.14 | d9 | air |  |
| 10 | -21.86 | 1 | 1.71999 / 50.3 | element 6 |
| 11 | 23.02 | 2.5 | 1.68893 / 31.1 | element 7 |
| 12 | -62.92 | d12 | air |  |
| 13 | infinity | 1.1 | air | stop |
| 14 | 231.67 | 1.8 | 1.80518 / 25.4 | element 8 |
| 15 | -49.5 | 0.12 | air | asphere |
| 16 | 88.82 | 1.1 | 1.84665 / 23.8 | element 9 |
| 17 | 19.67 | 3.9 | 1.48749 / 70.2 | element 10 |
| 18 | -19.84 | d18 | air |  |
| 19 | -64.71 | 2.2 | 1.84665 / 23.8 | element 11 |
| 20 | -31.72 | 1.74 | air |  |
| 21 | -34.44 | 1.5 | 1.77249 / 49.6 | element 12 |
| 22 | -12902.89 | 4.2 | air |  |
| 23 | -16.92 | 1.5 | 1.77249 / 49.6 | element 13 |
| 24 | -115.97 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 15 | -20.62 | -4.947E-06 | 9.557E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Example 48 in text.md |
| f_2 | focal length | position 2 | 53.46 | mm | 0.214 | printed | Example 48 in text.md |
| f_3 | focal length | position 3 | 100.96 | mm | 0.404 | printed | Example 48 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant of surface 15 is printed as -2.062E-01. With 10^+1, as printed for this surface
  in examples 44 and 51, the light meets ten times better; the same holds for examples 47 and 49.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0087 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
