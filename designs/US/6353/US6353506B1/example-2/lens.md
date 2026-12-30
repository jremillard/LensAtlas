# Zoom lens, 14 elements, 7.49 to 21.32 mm, f/2.73 to 3.59

- lens: US6353506B1/example-2
- source: US6353506B1
- example: Example 2 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.49 to 21.32
- f_number: 2.73 to 3.59
- half_field_deg: 33.3 to 12.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Compact zoom lens and a camera using the zoom
lens". It has 14 elements and 3 aspheric surfaces. The focal length is 7.49 to 21.32 mm at f/2.73 to
3.59, with a half field of 33.3 to 12.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d18 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.49 | 2.73 | 33.3 | 1.6 | 11.79 | 5.515 | 4.835 | 1 | 3.354945 |
| 2 | 12.47 | not given | not given | 6.94 | 6.45 | 3.201 | 7.149 | 1 | 3.339885 |
| 3 | 21.32 | 3.59 | 12.1 | 12.28 | 1.11 | 1.364 | 8.986 | 1 | 3.316811 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.156 | 1.4 | 1.84666 / 23.78 | element 1 |
| 2 | 28.132 | 2.62 | 1.7725 / 49.62 | element 2 |
| 3 | 128.4 | 0.1 | air |  |
| 4 | 20.955 | 2.22 | 1.7725 / 49.62 | element 3 |
| 5 | 50.996 | d5 | air |  |
| 6 | 1000 | 0.03 | 1.50703 / 53.43 | element 4, asphere |
| 7 | 143.455 | 0.97 | 1.8061 / 40.73 | element 5 |
| 8 | 6.301 | 2.7 | air |  |
| 9 | -16.892 | 0.8 | 1.60311 / 60.69 | element 6 |
| 10 | 7.803 | 3.87 | 1.834 / 37.34 | element 7 |
| 11 | -28.499 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 14.098 | 0.03 | 1.50703 / 53.43 | element 8, asphere |
| 14 | 15.088 | 2.81 | 1.58913 / 61.25 | element 9 |
| 15 | -19.434 | 0.1 | air |  |
| 16 | 7.426 | 2.53 | 1.62299 / 58.12 | element 10 |
| 17 | 19.392 | 0.8 | 1.84666 / 23.78 | element 11 |
| 18 | 5.96 | d18 | air |  |
| 19 | -17.619 | 1 | 1.84666 / 23.78 | element 12 |
| 20 | -54.253 | 0.1 | air |  |
| 21 | 14.179 | 3.4 | 1.7433 / 49.22 | element 13 |
| 22 | -28.769 | 0.1 | 1.50703 / 55.43 | element 14 |
| 23 | -19.491 | d23 | air | asphere |
| 24 | infinity | 3.332 | 1.5168 / 64.2 | filters as one block |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 9.79867E-05 | -8.51838E-07 | 5.84308E-09 | -3.28416E-11 |
| 13 | -5.4216 | 8.87326E-05 | -2.32001E-07 | -9.22059E-08 | 2.40577E-09 |
| 23 | -0.84221 | 3.13701E-04 | -1.18733E-06 | -2.37535E-09 | -1.19234E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.49 | mm | 0.03 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 12.47 | mm | 0.0499 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 21.32 | mm | 0.0853 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space between the last lens and the filter is "arbitrary" in the table; 1 mm is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
