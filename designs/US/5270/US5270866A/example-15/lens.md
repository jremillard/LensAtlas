# Zoom lens, 8 elements, 36 to 68 mm, f/3.6 to 6.3

- lens: US5270866A/example-15
- source: US5270866A
- example: Example 15 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 3.6 to 6.3
- half_field_deg: 31 to 17.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 8 elements and 2
aspheric surfaces. The focal length is 36 to 68 mm at f/3.6 to 6.3, with a half field of 31 to 17.65
degrees. The table gives 2 positions.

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
| 1 | 36 | 3.6 | 31 | 5.89 | 8.88 | 12.29822 |
| 2 | 68 | 6.3 | 17.65 | 0.99 | 2.17 | 39.78678 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -142.73 | 1.19 | 1.7725 / 49.6 | element 1 |
| 2 | 18.08 | 0.39 | air | asphere |
| 3 | 15.84 | 3.5 | 1.64769 / 33.8 | element 2 |
| 4 | 43.89 | d4 | air |  |
| 5 | 24.09 | 2.83 | 1.57135 / 53 | element 3 |
| 6 | -60.56 | 0.09 | air |  |
| 7 | 11.08 | 2.85 | 1.57135 / 53 | element 4 |
| 8 | 45.12 | 1.24 | air |  |
| 9 | -48.6 | 2.01 | 1.84666 / 23.9 | element 5 |
| 10 | 12.04 | 1.16 | air |  |
| 11 | 24.03 | 2.14 | 1.64769 / 33.8 | element 6 |
| 12 | -19.08 | 1 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -24.01 | 2.85 | 1.72825 / 28.5 | element 7 |
| 15 | -11.61 | 1.93 | air |  |
| 16 | infinity | 1.27 | 1.72 / 50.2 | element 8, asphere |
| 17 | -51.8 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 2.08E-05 | 9.55E-06 | -1.03E-08 | 1.66E-07 | 9.24E-11 | -1.38E-09 | 7.38E-12 | 9.5E-12 |
| 16 | 0 | -5.8E-02 | 7.37E-05 | -1.57E-04 | 1.11E-06 | -2.94E-07 | -1.1E-09 | -7.33E-09 | 3.74E-11 | 2.68E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Example 15 in text.md |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | Example 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the text prints R14 = 24.01. With -24.01 both focal lengths follow; in all other
  examples this radius is negative too.
- The table was read by an AI from the text of the patent and traced before it was taken.
