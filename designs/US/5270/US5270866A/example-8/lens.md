# Zoom lens, 8 elements, 36.5 to 97.3 mm, f/3.4 to 7.7

- lens: US5270866A/example-8
- source: US5270866A
- example: Example 8 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.5 to 97.3
- f_number: 3.4 to 7.7
- half_field_deg: 30.7 to 12.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 8 elements and 2
aspheric surfaces. The focal length is 36.5 to 97.3 mm at f/3.4 to 7.7, with a half field of 30.7 to
12.5 degrees. The table gives 3 positions.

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
| 1 | 36.5 | 3.4 | 30.7 | 16.07 | 13.11 | 10.67198 |
| 2 | 70.7 | not given | not given | 1.05 | 8.37 | 31.838 |
| 3 | 97.3 | 7.7 | 12.5 | 0.69 | 2.45 | 58.21378 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -88.79 | 1.95 | 1.72 / 50.2 | element 1 |
| 2 | 27.82 | 0.58 | air |  |
| 3 | 21.34 | 3.58 | 1.68893 / 31.1 | element 2, asphere |
| 4 | 45.98 | d4 | air |  |
| 5 | 33.1 | 3.36 | 1.57135 / 53 | element 3 |
| 6 | -59.4 | 0.59 | air |  |
| 7 | 16.68 | 3.06 | 1.57135 / 53 | element 4 |
| 8 | 98.52 | 0.72 | air |  |
| 9 | -53.22 | 4.33 | 1.84666 / 23.9 | element 5 |
| 10 | 19.17 | 0.72 | air |  |
| 11 | 41.1 | 3.69 | 1.68893 / 31.1 | element 6 |
| 12 | -27.53 | 1.59 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -34.08 | 3.96 | 1.68893 / 31.1 | element 7 |
| 15 | -15.52 | 2.75 | air |  |
| 16 | -58.6 | 1.69 | 1.66672 / 48.3 | element 8, asphere |
| 17 | -94.33 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 3 | 0 | 3.063E-05 | -7.446E-06 | -2.976E-08 | 7.224E-11 | -3.603E-13 |
| 16 | 0 | -3.597E-02 | -6.077E-05 | -7.158E-08 | -8.399E-10 | -5.079E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.5 | mm | 0.146 | printed | Example 8 in text.md |
| f_2 | focal length | position 2 | 70.7 | mm | 0.283 | printed | Example 8 in text.md |
| f_3 | focal length | position 3 | 97.3 | mm | 0.389 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
