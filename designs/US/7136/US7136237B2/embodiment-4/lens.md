# Zoom lens, 12 elements, 7.22 to 40.66 mm, f/2.91 to 4.41

- lens: US7136237B2/embodiment-4
- source: US7136237B2
- example: Numerical embodiment 4 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.22 to 40.66
- f_number: 2.91 to 4.41
- half_field_deg: 31.95 to 6.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system". It has 12 elements and 6
aspheric surfaces. The focal length is 7.22 to 40.66 mm at f/2.91 to 4.41, with a half field of
31.95 to 6.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d10 | d17 | d20 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.22 | 2.91 | 31.95 | 0.6 | 16.9 | 6.48 | 4.7 | 0.803052 |
| 2 | 24.5 | 4.2 | 10.4 | 8.19 | 2.85 | 7.42 | 14.3 | 0.7961897 |
| 3 | 40.66 | 4.41 | 6.3 | 14.58 | 1.33 | 16.43 | 11.34 | 0.788538 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.229 | 3.33 | 1.63733 / 58.7 | element 1 |
| 2 | -115.75 | 0.05 | 1.57159 / 13.5 | thin resin layer, element 2 |
| 3 | -4474.963 | d3 | air | asphere |
| 4 | 18.941 | 0.75 | 1.885 / 41 | element 3 |
| 5 | 6.14 | 3.55 | air |  |
| 6 | -11.777 | 0.7 | 1.7743 / 50.2 | element 4 |
| 7 | 61.767 | 0.12 | air |  |
| 8 | 13.648 | 1.68 | 1.85 / 23 | element 5 |
| 9 | 46.001 | 0.05 | 1.57159 / 13.5 | thin resin layer, element 6 |
| 10 | 1925.768 | d10 | air | asphere |
| 11 | infinity | 0.24 | air | stop |
| 12 | 8.071 | 1.89 | 1.59758 / 37.2 | element 7, asphere |
| 13 | -28.398 | 1.22 | air |  |
| 14 | 9.347 | 0.05 | 1.57159 / 13.5 | thin resin layer, element 8, asphere |
| 15 | 9.107 | 1.63 | 1.78 / 50 | element 9 |
| 16 | -26.41 | 0.75 | 1.85 / 23 | element 10 |
| 17 | 5.751 | d17 | air |  |
| 18 | 20.828 | 0.05 | 1.57159 / 13.5 | thin resin layer, element 11, asphere |
| 19 | 13.441 | 1.85 | 1.71986 / 27.5 | element 12, asphere |
| 20 | -157.047 | d20 | air |  |
| 21 | infinity | 1.2 | 1.51633 / 64.2 | plate |
| 22 | infinity | 0.72 | 1.55232 / 63.5 | plate |
| 23 | infinity | 0.8 | air |  |
| 24 | infinity | 0.5 | 1.50378 / 66.9 | plate |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -2.024392e+22 | 2.943412E-06 | 3.453754E-08 | -3.601493E-10 | 1.430522E-12 |
| 10 | -1609220000000000 | 1.25915E-04 | -1.22993E-06 | 1.90144E-07 | -3.11426E-09 |
| 12 | -2.9616 | 5.56632E-04 | -1.10254E-05 | 4.20652E-07 | -1.10624E-08 |
| 14 | -0.541148 | -1.76849E-04 | 3.88219E-06 | -7.81247E-07 | 3.20961E-08 |
| 18 | -0.722712 | 4.5289E-05 | -4.39659E-06 | 1.40067E-07 | -1.29251E-09 |
| 19 | -23.8712 | 7.49915E-04 | -1.82994E-05 | 3.91744E-07 | -6.07532E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.22 | mm | 0.0289 | printed | Numerical embodiment 4 in text.md |
| f_2 | focal length | position 2 | 24.5 | mm | 0.098 | printed | Numerical embodiment 4 in text.md |
| f_3 | focal length | position 3 | 40.66 | mm | 0.163 | printed | Numerical embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The layers of index 1.57159 are a resin with 20 % of tiny ITO particles (indium tin oxide).
- The middle focal length is printed as 24.5 in the heading and as 25.40 above the spaces; the table
  gives 24.48.
- The conic constants of surfaces 3 and 10 are enormous (-2 x 10^22 and -1.6 x 10^15), as printed.
  With them these surfaces are flat except for the aspheric terms. Ray tracing programs can fail
  there; with flat surfaces (radius infinity, K = 0) and the same aspheric terms the result is the
  same.
- The table was read by an AI from the text of the patent and traced before it was taken.
