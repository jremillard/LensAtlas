# Zoom lens, 6 elements, 5.8 to 14.159 mm, f/2.81 to 4.42

- lens: US6829102B2/embodiment-1
- source: US6829102B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 14.159
- f_number: 2.81 to 4.42
- half_field_deg: 40.07 to 18.24
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, and camera and portable information
terminal for utilizing zoom lens". It has 6 elements and 4 aspheric surfaces. The focal length is
5.8 to 14.159 mm at f/2.81 to 4.42, with a half field of 40.07 to 18.24 degrees. The table gives 3
positions.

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
| 1 | 5.8 | 2.81 | 40.07 | 14.12 | 1.563 | 4.712 | 1.933207 |
| 2 | 10.321 | not given | not given | 4.79 | 9.12 | 4.022 | 1.932668 |
| 3 | 14.159 | 4.42 | 18.24 | 1.7 | 15.52 | 3.09 | 1.933039 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.052 | 1.54 | 1.773 / 49.6 | element 1 |
| 2 | 5.488 | 2.96 | air | asphere |
| 3 | 13.481 | 3.33 | 1.847 / 23.8 | element 2, asphere |
| 4 | 46.348 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 8.54 | 4 | 1.83369 / 43.11 | element 3, asphere |
| 7 | -19.184 | 2.23 | 1.78376 / 25.65 | element 4 |
| 8 | 7.311 | 0.72 | air |  |
| 9 | 24.627 | 1.76 | 1.62797 / 59.48 | element 5 |
| 10 | -13.316 | d10 | air |  |
| 11 | 16.333 | 1.93 | 1.487 / 70.4 | element 6, asphere |
| 12 | -142.046 | d12 | air |  |
| 13 | infinity | 3.25 | 1.5168 / 64.2 | filter or cover plate |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.83389 | -2.39153E-05 | 5.82936E-06 | -2.27984E-07 | 3.1235E-09 |
| 3 | 0.14308 | 6.13477E-06 | 7.36155E-07 | -4.44635E-08 | 8.38997E-10 |
| 6 | -0.36782 | -7.15076E-05 | -1.86198E-06 | 1.8104E-07 | -6.28811E-09 |
| 11 | -0.41879 | -9.75228E-05 | 4.51237E-06 | -1.51236E-07 | 2.37344E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.0232 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 10.321 | mm | 0.0413 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 14.159 | mm | 0.0566 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the text gives A10 of surface 2 with a positive power of ten; the minus sign of the
  exponent is lost.
- Misprint: the table prints 8.33 for the thickness of surface 3. With 3.33 the three focal lengths
  come out as printed and the image stays in one place.
- Misprint: the text prints K of surface 2 as 0.83389 and K of surface 6 as 0.36782. With minus
  signs the light meets in one point (spot on the axis 5 instead of 80 micrometres and more).
- Misprint: the text prints A10 of surface 11 as 2.37344E-8. With E-9, a size that goes with its
  other terms, the edge of the picture is sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
