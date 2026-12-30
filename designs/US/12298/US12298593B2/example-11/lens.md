# Zoom lens, 12 elements, 20.5 to 27 mm, f/3.98168 to 4.45032

- lens: US12298593B2/example-11
- source: US12298593B2
- example: Example 11, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 20.5 to 27
- f_number: 3.98168 to 4.45032
- half_field_deg: 49.7319 to 39.0785
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon from a patent on optical systems with two focusing groups. It has 12 elements
and 6 aspheric surfaces. The focal length is 20.5 to 27 mm at f/3.98168 to 4.45032, with a half
field of 49.7319 to 39.0785 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d6 | d9 | d12 | d14 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 20.5 | infinity | 3.98168 | 49.7319 | 19.4177 | 5.8637 | 4.0208 | 5.4611 | 3.5448 | 0.9537 |
| 2 | not given | 190.2532 | not given | not given | 19.4177 | 4.8842 | 5.0002 | 4.917 | 4.0891 | 0.9537 |
| 3 | 27 | infinity | 4.45032 | 39.0785 | 3.0621 | 5.8637 | 4.0208 | 5.4611 | 4.8933 | 4.4438 |
| 4 | not given | 259.2733 | not given | not given | 3.0622 | 4.6753 | 5.2088 | 4.8304 | 5.524 | 4.4438 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.0633 | 2.7 | 1.63854 / 55.34 | element 1 |
| 2 | 18.2077 | 12.4865 | air | asphere |
| 3 | 495.8681 | 2 | 1.832199 / 40.1 | element 2 |
| 4 | 44.2568 | 9.5236 | air | asphere |
| 5 | 52.5025 | 4.8 | 1.903658 / 31.31 | element 3 |
| 6 | 159.6343 | d6 | air |  |
| 7 | 57.0442 | 1.3 | 1.903658 / 31.31 | element 4 |
| 8 | 30.3255 | 4.5545 | 1.834 / 37.18 | element 5 |
| 9 | -195.4912 | d9 | air |  |
| 10 | 34.2035 | 4.3182 | 1.48749 / 70.32 | element 6 |
| 11 | -47.4756 | 2.2701 | 1.784696 / 26.29 | element 7 |
| 12 | 111.8345 | d12 | air |  |
| 13 | infinity | 3 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | 47.8005 | 3.0298 | 1.801 / 34.92 | element 8, asphere |
| 16 | -89.2527 | 1.393 | air | asphere |
| 17 | 147.9048 | 1.2 | 1.717 / 47.97 | element 9 |
| 18 | 18.1175 | 5.5049 | 1.49782 / 82.57 | element 10 |
| 19 | -21.4691 | d19 | air |  |
| 20 | -28.3302 | 1.3 | 1.800999 / 34.97 | element 11, asphere |
| 21 | 40.6201 | 1.9545 | air |  |
| 22 | 42.1307 | 3.1144 | 1.5168 / 64.13 | element 12, asphere |
| 23 | infinity | 19.0966 | air |  |
| 24 | infinity | 1.6 | 1.5168 / 64.13 | filter |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1 | 8.83674E-06 | 1.69121E-08 | -7.80852E-13 | -2.62893E-14 | 2.9153E-16 |
| 4 | -1 | 4.63846E-06 | -4.54541E-09 | 8.68492E-12 | -6.95178E-14 | 9.9796E-17 |
| 15 | -1 | -1.84011E-05 | -1.16137E-07 | 2.01508E-10 | -2.76953E-11 | -1.2398E-13 |
| 16 | 0 | 2.4823E-06 | -1.3857E-08 | -4.12767E-09 | 5.44261E-11 | -6.062E-13 |
| 20 | -1 | 6.56671E-05 | -4.14077E-07 | 7.3029E-11 | 2.75237E-11 | -1.6734E-13 |
| 22 | 0 | -9.56724E-05 | 5.39674E-07 | -2.0438E-09 | 1.77405E-14 | 2.5533E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.5 | mm | 0.082 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 27 | mm | 0.108 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 2 and 4 are the settings for a near object. Their focal lengths are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
