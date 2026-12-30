# Zoom lens, 7 elements, 4.85 to 14 mm, f/2.84 to 5.25

- lens: US6757111B2/embodiment-2
- source: US6757111B2
- example: Second embodiment in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.85 to 14
- f_number: 2.84 to 5.25
- half_field_deg: 30.95 to 11.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nidec Copal Corporation from the patent "Zoom lens". It has 7 elements and 3 aspheric
surfaces. The focal length is 4.85 to 14 mm at f/2.84 to 5.25, with a half field of 30.95 to 11.3
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 4.85 | 2.84 | 30.95 | 12.514 | 3.77 | 1.361 | 1.000999 |
| 2 | 9.425 | 4.08 | 16.5 | 4.847 | 9.385 | 1.161 | 1.00328 |
| 3 | 14 | 5.25 | 11.3 | 1.91 | 14.681 | 1.361 | 1.005968 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.073 | 1.5 | 1.80432 / 40.9 | element 1 |
| 2 | 5.265 | 2.5 | air | asphere |
| 3 | 9.175 | 2.05 | 1.92286 / 20.9 | element 2 |
| 4 | 17.23 | d4 | air |  |
| 5 | infinity | 0.6 | air | stop |
| 6 | 7.947 | 1.8 | 1.5145 / 63.1 | element 3, asphere |
| 7 | -16.294 | 0.2 | air |  |
| 8 | 5.516 | 2.25 | 1.7859 / 43.9 | element 4 |
| 9 | -8.243 | 0.8 | 1.72825 / 28.3 | element 5 |
| 10 | 3.049 | d10 | air |  |
| 11 | 24.708 | 2.5 | 1.58323 / 59.5 | element 6 |
| 12 | -9.297 | d12 | air | asphere |
| 13 | infinity | 1.7 | 1.5168 / 64.2 | element 7 |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.68 | 9.29638E-05 | -3.43351E-06 | 3.76793E-07 | -1.12877E-08 |
| 6 | -1.945 | -6.63486E-05 | -1.90989E-05 | 4.36486E-06 | -4.84865E-07 |
| 12 | -3.7 | -1.25945E-05 | -9.45222E-06 | -3.95032E-07 | 4.69346E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.85 | mm | 0.0194 | printed | Second embodiment in text.md |
| f_2 | focal length | position 2 | 9.425 | mm | 0.0377 | printed | Second embodiment in text.md |
| f_3 | focal length | position 3 | 14 | mm | 0.056 | printed | Second embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent writes epsilon = 1 + K in its equation; the table here gives K.
- The table was read by an AI from the text of the patent and traced before it was taken.
