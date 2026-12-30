# Zoom projection lens, 15 elements, 15.95 to 30.96 mm, f/2.29 to 3.21

- lens: US7394599B2/table-15
- source: US7394599B2
- example: Table 15 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.95 to 30.96
- f_number: 2.29 to 3.21
- half_field_deg: 32.98 to 18.125
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 15 elements and 2 aspheric surfaces. The focal length is
15.95 to 30.96 mm at f/2.29 to 3.21. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d2 | d13 | d25 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 15.95 | 2.29 | 32.98 | 5.58 | 22.22 | 34 | 0.4792461 |
| 2 | 23.95 | 2.79 | 23.07 | 6.55 | 7.36 | 47.89 | 0.4764942 |
| 3 | 30.96 | 3.21 | 18.125 | 1.48 | 1.05 | 59.27 | 0.4626279 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.911 | 1.4 | 1.6968 / 55.48 | element 1 |
| 2 | 83.333 | d2 | air |  |
| 3 | 69.378 | 2.25 | 1.80139 / 45.45 | element 2, asphere |
| 4 | 15.11 | 4.94 | air |  |
| 5 | -49.116 | 1.8 | 1.801 / 34.97 | element 3 |
| 6 | 22.6 | 5.09 | 1.74077 / 27.75 | element 4 |
| 7 | -40.327 | 4.32 | air |  |
| 8 | -12.563 | 3.26 | 1.6968 / 55.48 | element 5 |
| 9 | -27.112 | 0.2 | air |  |
| 10 | 573.647 | 3.93 | 1.8042 / 46.49 | element 6 |
| 11 | -26.603 | 0.72 | air |  |
| 12 | -21.407 | 2 | 1.48749 / 70.45 | element 7 |
| 13 | -57.392 | d13 | air |  |
| 14 | 27.415 | 5.35 | 1.497 / 81.61 | element 8 |
| 15 | -118.196 | 0.03 | air |  |
| 16 | 37.269 | 3.42 | 1.48749 / 70.45 | element 9 |
| 17 | 248.659 | 5.5 | air |  |
| 18 | -34.573 | 1.06 | 1.8042 / 46.49 | element 10 |
| 19 | 17.779 | 5.97 | 1.58313 / 59.46 | element 11 |
| 20 | -92.701 | 0.2 | air | asphere |
| 21 | 35.109 | 6.5 | 1.58913 / 61.25 | element 12 |
| 22 | -27.366 | 0.2 | air |  |
| 23 | -841.004 | 4.46 | 1.8042 / 46.49 | element 13 |
| 24 | 16.832 | 6.51 | 1.48749 / 70.45 | element 14 |
| 25 | -57.402 | d25 | air |  |
| 26 | 77.807 | 3 | 1.8042 / 46.49 | element 15 |
| 27 | -219.463 | 0.63 | air |  |
| 28 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -74.2197 | 6.98954E-05 | -2.52692E-07 | 2.01273E-09 | -9.38895E-12 | 2.55254E-14 |
| 20 | -70.888 | 9.74075E-06 | 4.70139E-08 | -9.24242E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.95 | mm | 0.0638 | printed | Table 15 in text.md |
| f_2 | focal length | position 2 | 23.95 | mm | 0.0958 | printed | Table 15 in text.md |
| f_3 | focal length | position 3 | 30.96 | mm | 0.124 | printed | Table 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 3 (211): the patent prints A4 = 5.98954E-05. With that the picture is blurred by 0.2 mm
  toward the edge. 6.98954E-05 makes it sharp to 0.003 mm over the whole field, and no other single
  digit does, so the first digit is a misprint.
- Surface 14 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
