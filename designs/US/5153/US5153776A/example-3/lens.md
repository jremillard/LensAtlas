# Zoom lens, 10 elements, 28.8 to 102.87 mm, f/2.88 to 8.17

- lens: US5153776A/example-3
- source: US5153776A
- example: Example 3 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 102.87
- f_number: 2.88 to 8.17
- half_field_deg: 37.4 to 11.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide angle zoom lens system". It has 10
elements and 2 aspheric surfaces. The focal length is 28.8 to 102.87 mm at f/2.88 to 8.17, with a
half field of 37.4 to 11.7 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d17 | d21 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 2.88 | 37.4 | 28.99 | 15.14 | 6.74 |
| 2 | 54.4 | 5.04 | 21.3 | 19.4 | 4.64 | 35.37 |
| 3 | 102.87 | 8.17 | 11.7 | 2.1 | 1 | 72.79 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.9 | 1.8 | 1.7725 / 49.66 | element 1 |
| 2 | 19.349 | 12.16 | air |  |
| 3 | -848.9 | 1.4 | 1.72916 / 54.68 | element 2 |
| 4 | 87.206 | 0.43 | air |  |
| 5 | 32.332 | 2.93 | 1.80518 / 25.43 | element 3 |
| 6 | 49.3 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 27.313 | 3.08 | 1.51633 / 64.15 | element 4, asphere |
| 9 | 72 | 0.08 | air |  |
| 10 | 21.007 | 3.09 | 1.51633 / 64.15 | element 5 |
| 11 | -125.314 | 3.91 | air |  |
| 12 | -57.057 | 1.21 | 1.80518 / 25.43 | element 6 |
| 13 | 22.425 | 1 | air |  |
| 14 | 204.738 | 3.26 | 1.58267 / 46.33 | element 7 |
| 15 | -26.902 | 0.2 | air |  |
| 16 | 64.053 | 2.6 | 1.59551 / 39.21 | element 8 |
| 17 | -47.918 | d17 | air |  |
| 18 | -28.996 | 3.21 | 1.80518 / 25.43 | element 9 |
| 19 | -18.484 | 3.42 | air |  |
| 20 | -16.805 | 1.5 | 1.7725 / 49.66 | element 10, asphere |
| 21 | 270.807 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -9.39E-06 | -5.3817E-08 | -1.7664E-11 |
| 20 | 0 | -2.079E-06 | 3.4889E-08 | 1.7625E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 6.74 | mm | 0.02 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 54.4 | mm | 0.218 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 35.37 | mm | 0.02 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 102.87 | mm | 0.411 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 72.79 | mm | 0.02 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms E, F and G are of 4th, 6th and 8th order; the text gives the formula without a
  conic constant.
- The radius of surface 9 is missing in the text. The three printed focal lengths and the three
  printed image distances all give the same value, 72.0 (all six agree within 0.01 mm). It is used
  here, not read from the page.
- The aspheric surface is number 8, as the heading of the coefficients says; at surface 9 the light
  would miss the focus by centimetres.
- The table was read by an AI from the text of the patent and traced before it was taken.
