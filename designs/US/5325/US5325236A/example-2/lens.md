# Zoom lens, 14 elements, 14.4 to 19.07 mm, f/3.5

- lens: US5325236A/example-2
- source: US5325236A
- example: Example 2 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.4 to 19.07
- f_number: 3.5
- half_field_deg: 56.35 to 48.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Ultra-wide-angle type zoom lens". It has 14
elements and 2 aspheric surfaces. The focal length is 14.4 to 19.07 mm at f/3.5, with a half field
of 56.35 to 48.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 17. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d25 |
|---|---|---|---|---|---|---|
| 1 | 14.4 | 3.5 | 56.35 | 1 | 10.5 | 41.16993 |
| 2 | 16.66 | 3.5 | not given | 2.98 | 4.62 | 45.07184 |
| 3 | 19.07 | 3.5 | 48.65 | 3.41 | 0.29 | 48.97069 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.32 | 3.1 | 1.6968 / 55.5 | element 1 |
| 2 | 27.059 | 11.19 | air |  |
| 3 | 84.636 | 8.2 | 1.60311 / 60.7 | element 2, asphere |
| 4 | 123.387 | d4 | air |  |
| 5 | 72.541 | 1.3 | 1.6968 / 55.5 | element 3 |
| 6 | 16.611 | 10.31 | air |  |
| 7 | -55.899 | 1.39 | 1.6968 / 55.5 | element 4 |
| 8 | 30.424 | 6.2 | 1.64769 / 33.8 | element 5 |
| 9 | -352.907 | 0.2 | air |  |
| 10 | 36.715 | 1.92 | 1.7725 / 49.6 | element 6 |
| 11 | 56.139 | d11 | air |  |
| 12 | 40.039 | 9.13 | 1.56732 / 42.8 | element 7 |
| 13 | -12.627 | 1.38 | 1.804 / 46.6 | element 8 |
| 14 | -17.039 | 1.72 | air |  |
| 15 | -13.996 | 0.9 | 1.804 / 46.6 | element 9 |
| 16 | -34.952 | 0.9 | air |  |
| 17 | infinity | 0.9 | air |  |
| 18 | 62.354 | 9.67 | 1.65426 / 31.4 | element 10 |
| 19 | -9.773 | 2.41 | 1.64769 / 33.8 | element 11 |
| 20 | 266.194 | 0.76 | air |  |
| 21 | -73.8 | 0.81 | 1.84666 / 23.9 | element 12 |
| 22 | 27.77 | 5.33 | 1.51633 / 64.1 | element 13 |
| 23 | -15.402 | 0.1 | air | asphere |
| 24 | 131.617 | 2.01 | 1.7725 / 49.6 | element 14 |
| 25 | -106.08 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.21747E-05 | -6.66817E-10 | -9.79462E-12 | 1.90943E-14 |
| 23 | 0 | 1.05046E-05 | -2.51878E-08 | 3.0708E-10 | -1.84711E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4 | mm | 0.0576 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 16.66 | mm | 0.0666 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 19.07 | mm | 0.0763 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
