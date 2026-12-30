# Zoom lens, 10 elements, 28.8 to 77.3 mm, f/3.5 to 4.5

- lens: US5576890A/example-1
- source: US5576890A
- example: Numerical Example 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 77.3
- f_number: 3.5 to 4.5
- half_field_deg: 36.9 to 15.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 1 aspheric
surface. The focal length is 28.8 to 77.3 mm at f/3.5 to 4.5, with a half field of 36.9 to 15.65
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.5 | 36.9 | 40.37 | 2.14 | 18.91 | 44.40158 |
| 2 | 52.36 | not given | not given | 11.65 | 10.74 | 10.31 | 52.99498 |
| 3 | 77.3 | 4.5 | 15.65 | 1.03 | 19.34 | 1.71 | 61.59225 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.039 | 1.8 | 1.7725 / 49.6 | element 1 |
| 2 | 23.561 | 6.9 | air |  |
| 3 | -13365.018 | 1.6 | 1.7725 / 49.6 | element 2 |
| 4 | 40.913 | 0.1 | air |  |
| 5 | 30.586 | 3.9 | 1.80518 / 25.4 | element 3 |
| 6 | 65.175 | d6 | air |  |
| 7 | 61.327 | 1.5 | 1.84666 / 23.9 | element 4 |
| 8 | 25.956 | 0.07 | air |  |
| 9 | 27.135 | 4 | 1.6968 / 55.5 | element 5 |
| 10 | -157.956 | 0.1 | air |  |
| 11 | 35.052 | 3.15 | 1.6968 / 55.5 | element 6 |
| 12 | -166.755 | d12 | air |  |
| 13 | infinity | 1.75 | air | stop |
| 14 | -51.65 | 2.1 | 1.80518 / 25.4 | element 7 |
| 15 | -25.09 | 1.3 | 1.60311 / 60.7 | element 8 |
| 16 | 46.084 | d16 | air |  |
| 17 | 122.517 | 1.3 | 1.80518 / 25.4 | element 9 |
| 18 | 31.966 | 0.42 | air |  |
| 19 | 35.15 | 5 | 1.58313 / 59.4 | element 10 |
| 20 | -37.015 | d20 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | 0 | 4.88934E-06 | -6.38115E-09 | 1.53483E-10 | -5.1793E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Numerical Example 1 in text.md |
| f_2 | focal length | position 2 | 52.36 | mm | 0.209 | printed | Numerical Example 1 in text.md |
| f_3 | focal length | position 3 | 77.3 | mm | 0.309 | printed | Numerical Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A8 of surface 20 is printed as 1.53483 x 10^-1. It is taken as 1.53483E-10: that power of ten
  gives the sharpest picture at the long end, and example 2 prints 1.11697E-10 there.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0067 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
