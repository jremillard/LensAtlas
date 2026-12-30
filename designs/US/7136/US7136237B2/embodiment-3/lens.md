# Zoom lens, 12 elements, 7.22 to 27.06 mm, f/2.91 to 3.92

- lens: US7136237B2/embodiment-3
- source: US7136237B2
- example: Numerical embodiment 3 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.22 to 27.06
- f_number: 2.91 to 3.92
- half_field_deg: 31.95 to 9.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system". It has 12 elements and 6
aspheric surfaces. The focal length is 7.22 to 27.06 mm at f/2.91 to 3.92, with a half field of
31.95 to 9.45 degrees. The table gives 3 positions.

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
| 1 | 7.22 | 2.91 | 31.95 | 0.6 | 10.23 | 3.86 | 4.7 | 0.8507435 |
| 2 | 17.49 | 3.73 | 14.4 | 4.96 | 2.67 | 5.21 | 10.12 | 0.8405307 |
| 3 | 27.06 | 3.92 | 9.45 | 8.87 | 1.34 | 10.1 | 9.08 | 0.8350021 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.85 | 3.32 | 1.6415 / 58.3 | element 1 |
| 2 | -139.734 | 0.05 | 1.57159 / 13.5 | thin resin layer, element 2 |
| 3 | -3211.428 | d3 | air | asphere |
| 4 | 16.608 | 0.75 | 1.885 / 41 | element 3 |
| 5 | 5.119 | 2.73 | air |  |
| 6 | -10.086 | 0.7 | 1.82097 / 45.8 | element 4 |
| 7 | 25.401 | 0.17 | air |  |
| 8 | 9.912 | 1.59 | 1.85715 / 25.3 | element 5 |
| 9 | 33.511 | 0.05 | 1.57159 / 13.5 | thin resin layer, element 6 |
| 10 | 1216.901 | d10 | air | asphere |
| 11 | infinity | 0.24 | air | stop |
| 12 | 7.838 | 1.47 | 1.84511 / 43.8 | element 7, asphere |
| 13 | 68.783 | 3.1 | air |  |
| 14 | 24.968 | 0.05 | 1.57159 / 13.5 | thin resin layer, element 8, asphere |
| 15 | 18.887 | 1.63 | 1.77924 / 50 | element 9 |
| 16 | -7.624 | 0.75 | 1.85 / 23 | element 10 |
| 17 | 14.349 | d17 | air |  |
| 18 | 18.358 | 0.05 | 1.57159 / 13.5 | thin resin layer, element 11, asphere |
| 19 | 14.145 | 1.74 | 1.85388 / 24.2 | element 12, asphere |
| 20 | -199.785 | d20 | air |  |
| 21 | infinity | 1.2 | 1.51633 / 64.2 | plate |
| 22 | infinity | 0.72 | 1.55232 / 63.5 | plate |
| 23 | infinity | 0.8 | air |  |
| 24 | infinity | 0.5 | 1.50378 / 66.9 | plate |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -2.024392e+22 | 1.118695E-05 | 1.3503961E-07 | -5.252088E-10 | 2.483281E-12 |
| 10 | -1609220000000000 | 3.92987E-04 | -5.70929E-07 | 7.62621E-07 | -2.32104E-08 |
| 12 | -2.40973 | 6.43096E-04 | -3.00634E-06 | 4.12803E-07 | -1.64138E-08 |
| 14 | -26.7342 | -7.63833E-04 | -3.48992E-05 | 4.82542E-07 | -1.12429E-07 |
| 18 | 2.29377 | 1.58598E-04 | -1.68138E-05 | 4.41247E-07 | -3.03243E-09 |
| 19 | -7.49797 | -2.60615E-04 | 3.27338E-05 | -8.99287E-07 | 5.88968E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.22 | mm | 0.0289 | printed | Numerical embodiment 3 in text.md |
| f_2 | focal length | position 2 | 17.49 | mm | 0.07 | printed | Numerical embodiment 3 in text.md |
| f_3 | focal length | position 3 | 27.06 | mm | 0.108 | printed | Numerical embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The layers of index 1.57159 are a resin with 20 % of tiny ITO particles (indium tin oxide).
- The conic constants of surfaces 3 and 10 are enormous (-2 x 10^22 and -1.6 x 10^15), as printed.
  With them these surfaces are flat except for the aspheric terms. Ray tracing programs can fail
  there; with flat surfaces (radius infinity, K = 0) and the same aspheric terms the result is the
  same.
- The table was read by an AI from the text of the patent and traced before it was taken.
