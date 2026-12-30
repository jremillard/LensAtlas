# Zoom lens, 8 elements, 36.1 to 81.6 mm, f/3.6 to 7.2

- lens: US5270866A/example-11
- source: US5270866A
- example: Example 11 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.1 to 81.6
- f_number: 3.6 to 7.2
- half_field_deg: 30.9 to 13.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 8 elements and 2
aspheric surfaces. The focal length is 36.1 to 81.6 mm at f/3.6 to 7.2, with a half field of 30.9 to
13.8 degrees. The table gives 3 positions.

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
| 1 | 36.1 | 3.6 | 30.9 | 13.8 | 12.69 | 10.51197 |
| 2 | 58 | not given | not given | 3 | 8.98 | 24.5017 |
| 3 | 81.6 | 7.2 | 13.8 | 2.24 | 2.45 | 49.10855 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -108.2 | 1.99 | 1.72 / 50.2 | element 1 |
| 2 | 28.03 | 1 | air |  |
| 3 | 21.52 | 3.06 | 1.68893 / 31.1 | element 2, asphere |
| 4 | 40.65 | d4 | air |  |
| 5 | 35.11 | 3.81 | 1.57135 / 53 | element 3 |
| 6 | -59.17 | 0.69 | air |  |
| 7 | 16.18 | 3.28 | 1.57135 / 53 | element 4 |
| 8 | 107.77 | 1 | air |  |
| 9 | -54.48 | 4.36 | 1.84666 / 23.9 | element 5 |
| 10 | 18.17 | 0.47 | air |  |
| 11 | 37.62 | 4.86 | 1.68893 / 31.1 | element 6 |
| 12 | -26.25 | 0.7 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -31.17 | 3.53 | 1.68893 / 31.1 | element 7 |
| 15 | -15.47 | 2.86 | air |  |
| 16 | -69.69 | 1.4 | 1.66672 / 48.3 | element 8, asphere |
| 17 | -86.9 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 3.134E-05 | -6.019E-06 | -7.611E-06 | 1.1E-07 | -3.365E-08 | -7.199E-10 | 9.151E-11 | 3.385E-12 | -4.708E-13 | 0 | 0 | 0 |
| 16 | 0 | -3.68E-02 | 2.39E-05 | -6.623E-05 | 9.441E-07 | -3.254E-09 | -2.797E-08 | -1.453E-09 | 2.333E-10 | -1.169E-11 | 2.767E-13 | -2.13E-15 | 2.362E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.1 | mm | 0.144 | printed | Example 11 in text.md |
| f_2 | focal length | position 2 | 58 | mm | 0.232 | printed | Example 11 in text.md |
| f_3 | focal length | position 3 | 81.6 | mm | 0.326 | printed | Example 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
