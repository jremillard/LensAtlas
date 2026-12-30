# Eyepiece, 3 elements, 63.48 mm, f/18.14

- lens: US11487050B2/table-2
- source: US11487050B2
- example: TABLE-US-00002 in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 63.48
- f_number: 18.14
- half_field_deg: 60 to 47
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by CANON KABUSHIKI KAISHA from the patent "Observation optical system and observation
apparatus including same". It has 3 elements and 3 aspheric surfaces. The focal length is 63.48 mm
at f/18.14, with a half field of 60 to 47 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d1 |
|---|---|---|---|---|
| 1 | 63.48 | 18.14 | 60 | 10 |
| 2 | 63.48 | 18.14 | 47 | 20 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air | stop |
| 2 | infinity | 11.72 | 1.48749 / 70.4 | element 1, asphere |
| 3 | -39.013 | 0.5 | air | asphere |
| 4 | -104.408 | 3.2 | 1.63400 / 23.9 | element 2 |
| 5 | -550.468 | 0.5 | air |  |
| 6 | -550.000 | 5 | 1.53110 / 56.0 | element 3 |
| 7 | -55.766 | 60.66 | air | asphere, Fresnel surface |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.89729E-06 | -8.84019E-10 | -1.25103E-12 | 1.57785E-15 |
| 3 | 0 | 8.01465E-06 | -1.13123E-08 | 6.33741E-12 | 0 |
| 7 | 0 | -1.82721E-06 | 2.989E-09 | -7.03142E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 63.48 | mm | 0.2539 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 63.48 | mm | 0.2539 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Surface 1 is the eye (diameter 3.50), and d1 is the distance of the eye, 10 or 20. The program had
  taken the diameter 3.50 for the distance. The display at the image plane is 66.68 and 53.16 high
  (half) at these two settings.
- Surface 7 is a Fresnel surface: it is flat, and the radius and the aspheric terms give the slopes
  of its grooves. The patent does not say more about the grooves.
