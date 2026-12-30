# Zoom lens, 8 elements, 5.32 to 15.2 mm, f/2.88 to 5.06

- lens: US6924939B2/example-1
- source: US6924939B2
- example: Numerical Example 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.32 to 15.2
- f_number: 2.88 to 5.06
- half_field_deg: 32.15 to 12.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system, and image pick-up apparatus
incorporating such zoom lens system". It has 8 elements and 3 aspheric surfaces. The focal length is
5.32 to 15.2 mm at f/2.88 to 5.06, with a half field of 32.15 to 12.45 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.32 | 2.88 | 32.15 | 14.28 | 2.91 | 2 | 0.62 | 1.646654 |
| 2 | 9.83 | not given | not given | 5.53 | 3.74 | 6.11 | 0.62 | 1.640183 |
| 3 | 15.2 | 5.06 | 12.45 | 1.62 | 2.68 | 12.12 | 0.62 | 1.621554 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 261 | 1.3 | 1.80238 / 40.8 | element 1 |
| 2 | 4.511 | 1.45 | air | asphere |
| 3 | 7.97 | 2 | 1.84666 / 23.9 | element 2 |
| 4 | 30 | d4 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | 6.02 | 1.7 | 1.74013 / 49.2 | element 3, asphere |
| 7 | -56.295 | 0.55 | air |  |
| 8 | 12.788 | 1.9 | 1.806098 / 40.9 | element 4 |
| 9 | -10.655 | 0.7 | 1.83243 / 24.6 | element 5 |
| 10 | 4.732 | d10 | air | asphere |
| 11 | 22.423 | 1.2 | 1.696797 / 55.5 | element 6 |
| 12 | 8266.268 | d12 | air |  |
| 13 | 24.797 | 1.2 | 1.72825 / 28.5 | element 7 |
| 14 | -34.226 | d14 | air |  |
| 15 | infinity | 2.3 | 1.51633 / 64.1 | element 8 |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.867613 | 2.5025E-04 | 1.03877E-06 | 7.73766E-08 | -5.19641E-09 |
| 6 | 0 | -3.09633E-04 | -9.90952E-06 | -1.5996E-07 | -8.23968E-09 |
| 10 | 0 | 1.25335E-03 | 9.57326E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.32 | mm | 0.0213 | printed | Numerical Example 1 in text.md |
| f_2 | focal length | position 2 | 9.83 | mm | 0.0393 | printed | Numerical Example 1 in text.md |
| f_3 | focal length | position 3 | 15.2 | mm | 0.0608 | printed | Numerical Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
