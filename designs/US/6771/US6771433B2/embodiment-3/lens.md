# Zoom lens, 9 elements, 4.33 to 10.19 mm, f/2.67 to 4.01

- lens: US6771433B2/embodiment-3
- source: US6771433B2
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.33 to 10.19
- f_number: 2.67 to 4.01
- half_field_deg: 40.7 to 19.11
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, variable magnification group, camera
unit and portable information terminal unit". It has 9 elements and 3 aspheric surfaces. The focal
length is 4.33 to 10.19 mm at f/2.67 to 4.01, with a half field of 40.7 to 19.11 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.33 | 2.67 | 40.7 | 10.82 | 1.44 | 3.25 | 1.000171 |
| 2 | 6.64 | not given | not given | 5.24 | 5.66 | 2.889 | 1.000279 |
| 3 | 10.19 | 4.01 | 19.11 | 1.4 | 11.33 | 2.748 | 1.000413 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.342 | 1.03 | 1.7725 / 49.62 | element 1 |
| 2 | 8.037 | 0.73 | air |  |
| 3 | 13.775 | 1 | 1.7433 / 49.33 | element 2 |
| 4 | 4.214 | 1.45 | air | asphere |
| 5 | 8.951 | 1.99 | 1.74077 / 27.76 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 5.685 | 3.04 | 1.8061 / 37.27 | element 4, asphere |
| 9 | -12.982 | 0.8 | 1.84666 / 23.78 | element 5 |
| 10 | 5.15 | 0.35 | air |  |
| 11 | 12.099 | 1.66 | 1.497 / 81.61 | element 6 |
| 12 | -12.099 | 0.12 | air |  |
| 13 | -71.229 | 1.3 | 1.497 / 81.61 | element 7 |
| 14 | -14.821 | d14 | air |  |
| 15 | 10.924 | 1.81 | 1.497 / 81.61 | element 8, asphere |
| 16 | 273.119 | d16 | air |  |
| 17 | infinity | 3.25 | 1.5168 / 64.2 | element 9 |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -1.7848E-03 | 2.57794E-06 | -1.85124E-05 | 2.70432E-06 | -2.2054E-07 | 4.63624E-09 | 3.18005E-10 | -1.58854E-11 |
| 8 | 0 | -2.95071E-04 | -3.13869E-05 | 5.35642E-06 | -4.09858E-07 | 0 | 0 | 0 | 0 |
| 15 | 0 | -3.31876E-04 | 2.64955E-05 | -1.9949E-06 | 5.74717E-08 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.33 | mm | 0.0173 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 6.64 | mm | 0.0266 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 10.19 | mm | 0.0408 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the space A at the wide end as 11.820. It is read as 10.820: only then does the
  printed focal length follow and does the image stay in place.
- The table was read by an AI from the text of the patent and traced before it was taken.
