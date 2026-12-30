# Zoom lens, 11 elements, 29.02 to 102.93 mm, f/4.3 to 9.06

- lens: US5691851A/example-57
- source: US5691851A
- example: Example 57 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.02 to 102.93
- f_number: 4.3 to 9.06
- half_field_deg: 36.7 to 11.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements and 4 aspheric
surfaces. The focal length is 29.02 to 102.93 mm at f/4.3 to 9.06, with a half field of 36.7 to
11.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d8 | d11 | d15 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 29.02 | 4.3 | 36.7 | 3.23 | 10.22 | 3.94 | 1.89 | 7.47 | 5.545615 |
| 2 | 57.35 | not given | not given | 2.74 | 6.98 | 6.28 | 3.65 | 1.6 | 27.34816 |
| 3 | 102.93 | 9.06 | 11.85 | 2.06 | 1.48 | 7.61 | 4.98 | 0.94 | 53.94791 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.6 | 2.9 | 1.846659 / 23.8 | element 1 |
| 2 | -133.737 | d2 | air |  |
| 3 | -38.396 | 1.2 | 1.743198 / 49.3 | element 2, asphere |
| 4 | 31.715 | d4 | air | asphere |
| 5 | 16.188 | 1.8 | 1.834 / 37.2 | element 3 |
| 6 | 17.832 | 3.65 | 1.58913 / 61.2 | element 4 |
| 7 | -17.609 | 1 | 1.755199 / 27.5 | element 5 |
| 8 | -35.961 | d8 | air |  |
| 9 | infinity | 2 | air | stop |
| 10 | -17.346 | 1.2 | 1.805181 / 25.4 | element 6, asphere |
| 11 | -99.21 | d11 | air |  |
| 12 | 100.108 | 3.7 | 1.73077 / 40.6 | element 7 |
| 13 | -18.145 | 0.3 | air | asphere |
| 14 | -26.073 | 2.3 | 1.51633 / 64.2 | element 8 |
| 15 | -17.716 | d15 | air |  |
| 16 | -83.277 | 1.2 | 1.804 / 46.6 | element 9 |
| 17 | 21.161 | 4.3 | 1.698947 / 30.1 | element 10 |
| 18 | 283.203 | 4.22 | air |  |
| 19 | -21.138 | 1.5 | 1.772499 / 49.6 | element 11 |
| 20 | -110.226 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0.0424469 | 1.352843E-06 | 5.73837E-09 | 8.67295E-12 |
| 4 | -0.547589 | 7.02788E-06 | -1.35496E-08 | 4.21134E-10 |
| 10 | 2.23721 | -5.06631E-05 | -3.083E-07 | 4.80718E-10 |
| 13 | -3.70488 | -6.7489E-05 | 2.51964E-07 | 6.44437E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.02 | mm | 0.116 | printed | Example 57 in text.md |
| f_2 | focal length | position 2 | 57.35 | mm | 0.229 | printed | Example 57 in text.md |
| f_3 | focal length | position 3 | 102.93 | mm | 0.412 | printed | Example 57 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness d18 is printed as "22". With 4.22, where "4." was lost, all three focal lengths
  follow within 0.07 %.
- The index of the first element is printed as 1.1846659; it is 1.846659.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0032 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
