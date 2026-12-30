# Camera lens with inner focusing, 6 elements, 58.5031 mm, f/2.884 to 3.0166

- lens: US9678305B2/example-3
- source: US9678305B2
- example: Example 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 58.5031
- f_number: 2.884 to 3.0166
- half_field_deg: 18.4621 to 17.3034
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens with inner focusing by Tamron from the patent "Inner focus lens". It has 6 elements
with 6 aspheric surfaces. The focal length is 58.5031 mm at f/2.884 to 3.0166, with a half field of
18.4621 to 17.3034 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index is at the e line (546.1 nm), Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 3.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | image height | d7 | d9 | d13 |
|---|---|---|---|---|---|---|---|---|
| 1 | 58.5031 | 2.884 | 18.4621 | infinity | 21.63 | 1.2117 | 6.4767 | 20.113 |
| 2 | not given | 3.0166 | 17.3034 | 301.6 | 21.63 | 3.0915 | 4.5969 | 20.113 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.4363 | 5.5 | 1.49845 / 81.21 |  |
| 2 | -300 | 0.5 | air |  |
| 3 | infinity | 1.8212 | air | stop |
| 4 | -44.7468 | 0.7 | 1.7231 / 29.27 |  |
| 5 | 373.5699 | 0.8417 | air |  |
| 6 | 20.891 | 3.3714 | 1.49856 / 81.16 | asphere |
| 7 | -33.7365 | d7 | air | asphere |
| 8 | 90.3752 | 0.65 | 1.58547 / 59.22 | asphere |
| 9 | 11.0161 | d9 | air | asphere |
| 10 | -23.8098 | 1.3706 | 1.82917 / 23.86 | asphere |
| 11 | -18.3476 | 7.8919 | air | asphere |
| 12 | -13.3351 | 0.7 | 1.49845 / 81.21 |  |
| 13 | -22.5577 | d13 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -6.66384E-05 | -3.5533E-07 | 6.24915E-10 | -8.69024E-12 |
| 7 | 0 | 4.36278E-06 | -1.41704E-07 | -1.53397E-10 | -3.28298E-12 |
| 8 | 0 | -1.17365E-05 | -9.5296E-08 | 5.84886E-10 | -3.14094E-12 |
| 9 | 0 | -9.90628E-06 | -6.68574E-07 | 8.71141E-09 | -6.97618E-11 |
| 10 | 0 | 8.76623E-05 | -4.76558E-07 | 1.66193E-08 | -8.96128E-11 |
| 11 | 0 | 5.77887E-05 | -5.3038E-07 | 1.24226E-08 | -7.91033E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 58.5031 | mm | 0.234 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the shortest object distance. It is calculated: at this distance the
  image lies at the printed place.
- The table was read by an AI from the text of the patent and traced before it was taken.
