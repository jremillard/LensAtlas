# Zoom lens, 9 elements, 5.97 to 16.88 mm, f/2.75 to 4.57

- lens: US6804064B2/embodiment-3
- source: US6804064B2
- example: Embodiment of Numeric Value 3 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.97 to 16.88
- f_number: 2.75 to 4.57
- half_field_deg: 39.2 to 15.32
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera, and portable information
terminal apparatus". It has 9 elements and 5 aspheric surfaces. The focal length is 5.97 to 16.88 mm
at f/2.75 to 4.57, with a half field of 39.2 to 15.32 degrees. The table gives 3 positions.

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
| 1 | 5.97 | 2.75 | 39.2 | 20.787 | 2.251 | 3.412 | 0.9675802 |
| 2 | 10.05 | not given | not given | 8.684 | 7.135 | 3.302 | 0.9734772 |
| 3 | 16.88 | 4.57 | 15.32 | 1.501 | 15.268 | 3.1 | 0.9899988 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.625 | 1.78 | 1.7725 / 49.62 | element 1 |
| 2 | 7.896 | 3.5 | air |  |
| 3 | -257.596 | 1.66 | 1.53048 / 55.78 | element 2 |
| 4 | 9.38 | 2.79 | air | asphere |
| 5 | 17.958 | 2.21 | 1.71736 / 29.5 | element 3 |
| 6 | 4031.046 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 8.784 | 1.8 | 1.7433 / 49.33 | element 4, asphere |
| 9 | 31.431 | 1 | air |  |
| 10 | 12.803 | 3.44 | 1.84666 / 23.78 | element 5 |
| 11 | 4.614 | 3.76 | 1.48749 / 70.44 | element 6 |
| 12 | 10.17 | 0.31 | air |  |
| 13 | 9.785 | 1.92 | 1.53048 / 55.78 | element 7, asphere |
| 14 | 55.076 | d14 | air | asphere |
| 15 | 31.377 | 2.1 | 1.53048 / 55.78 | element 8, asphere |
| 16 | -61.392 | d16 | air |  |
| 17 | infinity | 3.33 | 1.5168 / 64.2 | element 9 |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -2.82506E-04 | -5.09455E-06 | 4.2136E-07 | -2.45536E-08 | 6.13289E-10 | -1.81872E-12 | -2.00488E-13 | 2.67509E-15 |
| 8 | 0 | -7.51881E-05 | -7.69572E-07 | 8.48299E-09 | -8.02058E-11 | 0 | 0 | 0 | 0 |
| 13 | 0 | 8.13495E-07 | 7.17205E-08 | -8.19604E-09 | 3.04697E-08 | 0 | 0 | 0 | 0 |
| 14 | 0 | 3.42223E-04 | 8.05437E-06 | -8.19604E-09 | 3.04697E-08 | 0 | 0 | 0 | 0 |
| 15 | 0 | -9.84535E-05 | 4.84064E-06 | 1.99016E-07 | 3.43781E-09 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | Embodiment of Numeric Value 3 in text.md |
| f_2 | focal length | position 2 | 10.05 | mm | 0.0402 | printed | Embodiment of Numeric Value 3 in text.md |
| f_3 | focal length | position 3 | 16.88 | mm | 0.0675 | printed | Embodiment of Numeric Value 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lost minus sign: A6 of surface 8 is printed as 0.769572E-06. In the first embodiment it is
  -0.714E-06, and only with the minus sign does the light focus at full aperture.
- The table was read by an AI from the text of the patent and traced before it was taken.
