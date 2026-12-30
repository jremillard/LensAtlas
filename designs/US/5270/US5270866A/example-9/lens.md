# Zoom lens, 8 elements, 29.2 to 48.6 mm, f/3.6 to 5.5

- lens: US5270866A/example-9
- source: US5270866A
- example: Example 9 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.2 to 48.6
- f_number: 3.6 to 5.5
- half_field_deg: 36.5 to 24
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 8 elements and 2
aspheric surfaces. The focal length is 29.2 to 48.6 mm at f/3.6 to 5.5, with a half field of 36.5 to
24 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent also gives a term in r² (A2) for some surfaces, which changes the focal length: it
  counts in all focal lengths.
- The patent marks the even terms with A, B, C and the odd ones (r³, r⁵, r⁷ and r⁹) with A', B', C',
  D' (examples 7 to 14), or with a and b (examples 15 to 17). The formula itself is only a picture
  in the text; this order gives the printed focal lengths.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 29.2 | 3.6 | 36.5 | 6.15 | 5.96 | 10.33807 |
| 2 | 41 | not given | not given | 2.07 | 3.97 | 18.50577 |
| 3 | 48.6 | 5.5 | 24 | 1.27 | 2.32 | 25.2931 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -117.68 | 1.4 | 1.72 / 50.2 | element 1 |
| 2 | 20.47 | 0.29 | air |  |
| 3 | 13.95 | 2.26 | 1.68893 / 31.1 | element 2, asphere |
| 4 | 19.99 | d4 | air |  |
| 5 | 24.28 | 3.49 | 1.57135 / 53 | element 3 |
| 6 | -38.33 | 0.18 | air |  |
| 7 | 10.79 | 2.5 | 1.57135 / 53 | element 4 |
| 8 | 39.73 | 0.73 | air |  |
| 9 | -33.36 | 3.1 | 1.84666 / 23.9 | element 5 |
| 10 | 12.05 | 0.3 | air |  |
| 11 | 18.24 | 2.85 | 1.68893 / 31.1 | element 6 |
| 12 | -16.49 | 1.01 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -17.28 | 2.77 | 1.68893 / 31.1 | element 7 |
| 15 | -10.09 | 2.4 | air |  |
| 16 | -41.95 | 1.07 | 1.66672 / 48.3 | element 8, asphere |
| 17 | -36.5 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 4.818E-05 | -1.422E-05 | -2.838E-05 | 6.144E-07 | -2.69E-07 | -9.503E-09 | 1.64E-09 | 1.056E-10 | -1.997E-11 | 0 | 0 | 0 |
| 16 | 0 | -5.658E-02 | 5.65E-05 | -2.415E-04 | 5.273E-06 | 1.226E-07 | -3.693E-07 | -1.517E-08 | 7.281E-09 | -5.988E-10 | 4.509E-12 | -1.168E-13 | 2.784E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.2 | mm | 0.117 | printed | Example 9 in text.md |
| f_2 | focal length | position 2 | 41 | mm | 0.164 | printed | Example 9 in text.md |
| f_3 | focal length | position 3 | 48.6 | mm | 0.194 | printed | Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
