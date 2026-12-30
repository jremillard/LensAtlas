# Zoom lens, 2 elements, 29 to 53.999 mm, f/5.8 to 10.8

- lens: US5835281A/table-iv
- source: US5835281A
- example: Table IV in text.md
- type: zoom lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 53.999
- f_number: 5.8 to 10.8
- half_field_deg: 36.7 to 21.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Simplified zoom lens". It has 2
elements and 2 aspheric surfaces. The focal length is 29 to 53.999 mm at f/5.8 to 10.8, with a half
field of 36.7 to 21.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d4 |
|---|---|---|---|---|---|
| 1 | 29 | 5.8 | 36.7 | 15.385 | 9.236 |
| 2 | 37.386 | 7.49 | 30 | 11.25 | 19.886 |
| 3 | 53.999 | 10.8 | 21.8 | 6.85 | 40.988 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.1534 | 5 | 1.49023 / 57.6 | element 1, asphere |
| 2 | -6.563 | d2 | air | asphere |
| 3 | -11.8374 | 2.125 | 1.49023 / 57.6 | element 2 |
| 4 | -170.7822 | d4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 8.0831 | -5.8333E-04 | 4.3322E-05 | -1.1704E-05 | 3.278E-07 |
| 2 | 0.707 | 2.5623E-04 | -5.3181E-07 | -2.2455E-15 | 3.5746E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Table IV in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.236 | mm | 0.174 | printed | Table IV in text.md |
| f_2 | focal length | position 2 | 37.386 | mm | 0.15 | printed | Table IV in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 19.886 | mm | 0.224316 | printed | Table IV in text.md |
| f_3 | focal length | position 3 | 53.999 | mm | 0.216 | printed | Table IV in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 40.988 | mm | 0.323994 | printed | Table IV in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the aperture stop is immediately in front of the first lens. The text does not say at what
  distance, so surface 1 next to it is used.
- Misprint corrected: the space d2 at the middle position is 11.25, the patent text has 13.250. With
  it the printed focal length of 37.386 mm and back focus of 19.886 mm follow.
- The patent calls the aspheric terms A2 to A5. They belong to the powers 4, 6, 8 and 10: with them
  the light from the axis meets in one point.
- The table was read by an AI from the text of the patent and traced before it was taken.
