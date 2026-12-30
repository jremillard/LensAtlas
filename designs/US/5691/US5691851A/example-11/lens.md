# Zoom lens, 13 elements, 30 to 100 mm, f/3.7 to 8.2

- lens: US5691851A/example-11
- source: US5691851A
- example: Example 11 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30 to 100
- f_number: 3.7 to 8.2
- half_field_deg: 35.8 to 12.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements and 2 aspheric
surfaces. The focal length is 30 to 100 mm at f/3.7 to 8.2, with a half field of 35.8 to 12.2
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d5 | d10 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 30 | 3.7 | 35.8 | 1.1 | 9.98 | 3.08 | 12.75 | 6.548754 |
| 2 | 56.61 | not given | not given | 4.14 | 6.94 | 12.15 | 5.14 | 26.2462 |
| 3 | 100 | 8.2 | 12.2 | 9.2 | 1.87 | 22.63 | 1.94 | 47.81094 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -156.75 | 2.5 | 1.48749 / 70.2 | element 1 |
| 2 | -61.45 | d2 | air |  |
| 3 | -76.43 | 2 | 1.76182 / 26.5 | element 2 |
| 4 | -43.96 | 1.3 | 1.63854 / 55.4 | element 3 |
| 5 | 36.02 | d5 | air |  |
| 6 | 28.46 | 1 | 1.84666 / 23.8 | element 4 |
| 7 | 20.87 | 2.8 | 1.48749 / 70.2 | element 5 |
| 8 | 2361.46 | 0.3 | air |  |
| 9 | 34.03 | 2 | 1.60311 / 60.7 | element 6 |
| 10 | 699.53 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | -17.52 | 0.87 | 1.64769 / 33.8 | element 7 |
| 13 | -114.73 | 2 | air |  |
| 14 | -358.48 | 0.7 | 1.48749 / 70.2 | element 8 |
| 15 | 50.31 | 1.8 | 1.84666 / 23.8 | element 9 |
| 16 | -38.06 | 4.97 | air |  |
| 17 | 37.7 | 1.1 | 1.84666 / 23.8 | element 10 |
| 18 | 14.09 | 5.9 | 1.58313 / 59.4 | element 11 |
| 19 | -23.75 | d19 | air | asphere |
| 20 | -20.64 | 3.2 | 1.84666 / 23.8 | element 12 |
| 21 | -17.2 | 4 | air |  |
| 22 | -16.56 | 1.7 | 1.7725 / 49.6 | element 13, asphere |
| 23 | 253.94 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | 3.13 | 4.79E-05 | 2.18E-07 | 1.05E-10 |
| 22 | 0 | 1.69E-05 | 7.54E-08 | -9.87E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30 | mm | 0.12 | printed | Example 11 in text.md |
| f_2 | focal length | position 2 | 56.61 | mm | 0.226 | printed | Example 11 in text.md |
| f_3 | focal length | position 3 | 100 | mm | 0.4 | printed | Example 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant of surface 19 is printed as 3.13 x 10^-1. With 3.13 the light meets twelve
  times better at both ends of the zoom range, so that is used.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0044 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
