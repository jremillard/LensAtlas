# Zoom lens, 9 elements, 1 to 7.28 mm, f/2.05 to 2.8

- lens: US5546230A/example-3
- source: US5546230A
- example: Example 3 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.28
- f_number: 2.05 to 2.8
- half_field_deg: 28.04 to 4.19
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements and 5 aspheric
surfaces. The focal length is 1 to 7.28 mm at f/2.05 to 2.8, with a half field of 28.04 to 4.19
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d12 | d15 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.05 | 28.04 | 0.06 | 2.22 | 0.86 | 0.43 | 0.2049229 |
| 2 | 2.89 | not given | not given | 1.3 | 0.99 | 0.43 | 0.86 | 0.2037573 |
| 3 | 7.28 | 2.8 | 4.19 | 2.03 | 0.26 | 0.74 | 0.55 | 0.2052566 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.296 | 0.119 | 1.84666 / 23.8 | element 1, asphere |
| 2 | 1.708 | 0.087 | air |  |
| 3 | 1.844 | 1.043 | 1.618 / 63.4 | element 2 |
| 4 | -12.37 | d4 | air | asphere |
| 5 | 23.226 | 0.108 | 1.883 / 40.8 | element 3 |
| 6 | 0.785 | 0.376 | air |  |
| 7 | -1.707 | 0.108 | 1.51742 / 52.4 | element 4 |
| 8 | 1.038 | 0.293 | 1.84666 / 23.8 | element 5 |
| 9 | 7.705 | d9 | air |  |
| 10 | infinity | 0.19 | air | stop |
| 11 | 1.4 | 0.5 | 1.58913 / 61.2 | element 6, asphere |
| 12 | -33.436 | d12 | air |  |
| 13 | 2.024 | 0.108 | 1.84666 / 23.8 | element 7 |
| 14 | 0.958 | 0.565 | 1.58913 / 61.2 | element 8 |
| 15 | -3.091 | d15 | air | asphere |
| 16 | -2.208 | 0.108 | 1.8061 / 33.3 | element 9 |
| 17 | -5.576 | 0.5 | air | asphere |
| 18 | infinity | 0.869 | 1.51633 / 64.2 | plate |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.32E-04 | 1.91E-04 | -8.348E-05 | -1.024E-04 |
| 4 | 9.802 | 4.89E-03 | -1.166E-03 | -7.334E-04 | -2.577E-04 |
| 11 | -0.8659 | -1.251E-02 | 1.645E-03 | -4.915E-03 | 7.257E-03 |
| 15 | -1.202 | 5.381E-02 | 4.003E-02 | -9.558E-02 | 4.656E-02 |
| 17 | 18.18 | -1.533E-02 | 3.898E-01 | -1.103E+00 | 1.131E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 2.89 | mm | 0.0116 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 7.28 | mm | 0.0291 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a wide-angle focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
