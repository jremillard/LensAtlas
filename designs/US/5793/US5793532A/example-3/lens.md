# Zoom lens, 6 elements, 20.3 to 58.8 mm, f/4.65 to 8.07

- lens: US5793532A/example-3
- source: US5793532A
- example: Example 3 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.3 to 58.8
- f_number: 4.65 to 8.07
- half_field_deg: 40.45 to 16.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 6 elements and 3
aspheric surfaces. The focal length is 20.3 to 58.8 mm at f/4.65 to 8.07, with a half field of 40.45
to 16.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d6 | d9 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 20.3 | 4.65 | 40.45 | 7.2734 | 0.1315 | 11.1341 | 4.983391 |
| 2 | 34.5 | 6 | 26.75 | 2.3396 | 0.7412 | 8.3372 | 15.95244 |
| 3 | 58.8 | 8.07 | 16.5 | 2.8406 | 0.7596 | 2 | 45.2014 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -531.8413 | 1.32 | 1.6968 / 55.53 | element 1 |
| 2 | 17.7872 | d2 | air | asphere |
| 3 | 17.7413 | 4.3 | 1.58144 / 40.75 | element 2 |
| 4 | -58.8445 | 5.281 | air |  |
| 5 | -8.9689 | 1.25 | 1.84666 / 23.78 | element 3 |
| 6 | -14.9118 | d6 | air |  |
| 7 | 30.2262 | 4.136 | 1.48749 / 70.21 | element 4 |
| 8 | -9.6781 | 0.8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -49.2998 | 3.5 | 1.58144 / 40.75 | element 5 |
| 11 | -13.9118 | 2.556 | air |  |
| 12 | -9.415 | 1.8 | 1.741 / 52.65 | element 6, asphere |
| 13 | -1000 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.3874E-05 | 5.1712E-09 | -9.7423E-11 | -8.4192E-12 |
| 8 | 0 | 1.7826E-04 | 4.9387E-07 | 2.4971E-08 | -2.77E-10 |
| 12 | 0 | 9.3846E-05 | 4.2423E-07 | 1.2864E-08 | -5.2865E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.3 | mm | 0.0812 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 34.5 | mm | 0.138 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 58.8 | mm | 0.235 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints A4 of surface 8 as 0.17826 x 10^-9. It is read as 10^-3: only then is the image
  sharp, at all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
