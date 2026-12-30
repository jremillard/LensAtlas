# Zoom lens, 9 elements, 5.97 to 16.87 mm, f/2.6 to 4.3

- lens: US6829102B2/embodiment-14
- source: US6829102B2
- example: Embodiment 14 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.97 to 16.87
- f_number: 2.6 to 4.3
- half_field_deg: 39.22 to 15.54
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, and camera and portable information
terminal for utilizing zoom lens". It has 9 elements and 4 aspheric surfaces. The focal length is
5.97 to 16.87 mm at f/2.6 to 4.3, with a half field of 39.22 to 15.54 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.97 | 2.6 | 39.22 | 19.78 | 5.46 | 3.893 | 1.000384 |
| 2 | 10.04 | not given | not given | 8.29 | 10.89 | 3.715 | 0.9997124 |
| 3 | 16.87 | 4.3 | 15.54 | 1.5 | 19.928 | 3.321 | 0.9999627 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.096 | 1.2 | 1.7433 / 49.22 | element 1 |
| 2 | 9.022 | 1.62 | air |  |
| 3 | 16.486 | 1.2 | 1.8061 / 40.74 | element 2 |
| 4 | 6.973 | 2.71 | air | asphere |
| 5 | 14.807 | 2.46 | 1.7552 / 27.53 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 10.963 | 1.59 | 1.8155 / 44.54 | element 4, asphere |
| 9 | 39.731 | 1.19 | air |  |
| 10 | 7.5 | 1 | 1.834 / 37.34 | element 5 |
| 11 | 5 | 2.32 | 1.48749 / 70.44 | element 6 |
| 12 | 16.948 | 0.86 | 1.84666 / 23.78 | element 7 |
| 13 | 6.625 | 0.54 | air |  |
| 14 | 21.195 | 1.98 | 1.48749 / 70.44 | element 8 |
| 15 | -13.271 | d15 | air | asphere |
| 16 | 12.921 | 1.83 | 1.5168 / 64.2 | element 9, asphere |
| 17 | 37.822 | d17 | air |  |
| 18 | infinity | 1.98 | 1.5168 / 64.2 | filter or cover plate |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -4.18878E-04 | -5.57084E-06 | 2.338E-08 | -4.13692E-09 | 8.10103E-11 | -3.2028E-12 | 8.61126E-14 | -1.22318E-15 |
| 8 | 0 | -7.69893E-05 | 1.9748E-07 | -6.39629E-08 | 1.5088E-09 | 0 | 0 | 0 | 0 |
| 15 | 0 | -7.59877E-05 | -1.20101E-05 | 6.80472E-07 | -5.79809E-08 | 0 | 0 | 0 | 0 |
| 16 | 0 | -5.31574E-05 | 5.73963E-06 | -3.63619E-07 | 1.26225E-08 | -1.64982E-10 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | Embodiment 14 in text.md |
| f_2 | focal length | position 2 | 10.04 | mm | 0.0402 | printed | Embodiment 14 in text.md |
| f_3 | focal length | position 3 | 16.87 | mm | 0.0675 | printed | Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the text gives A10 of surface 4 with a positive power of ten; the minus sign of the
  exponent is lost.
- Misprint: the table prints 0.19 for the space behind surface 9. With 1.19 the three focal lengths
  come out as printed and the image stays in one place.
- The table was read by an AI from the text of the patent and traced before it was taken.
