# Compact zoom with a diffractive surface, 39.34 to 101.33 mm, example 9

- lens: US6154323A/example-9
- source: US6154323A
- example: Example 9, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.34 to 101.33
- f_number: 4.66 to 9.21
- half_field_deg: 27.97 to 11.99
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact film cameras, by Olympus. It has a front group that gathers light and a rear
group that spreads it, and only the space between them changes. One surface carries a fine
diffractive pattern, whose color error has the opposite sign of that of glass, so that few elements
are enough.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The diffractive surface is written as in the patent: a layer without thickness that has the index
  1001 at the d line (587.6 nm) and an Abbe number of -3.45. At another wavelength its index minus 1
  grows in proportion to the wavelength.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 |
|---|---|---|---|---|---|
| 1 | 39.34 | 4.66 | 27.97 | 12.18031 | 8.8 |
| 2 | 63.12 | 6.55 | 18.62 | 6.34159 | 29.46 |
| 3 | 101.33 | 9.21 | 11.99 | 2.7 | 62.64 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.85682 | 2 | 1.49241 / 57.66 | element 1 |
| 2 | 119.05071 | 2.55923 | air | asphere |
| 3 | -1570.55321 | 1.5 | 1.60342 / 38.03 | element 2 |
| 4 | 12.68943 | 8.73457 | 1.51633 / 64.14 | element 3 |
| 5 | -12.5639 | 1 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -37.67224 | 2 | 1.49241 / 57.66 | element 4, asphere |
| 8 | -42.6015 | 0 | 1001 / -3.45 | diffractive element |
| 9 | -42.60342 | 5.90749 | air | asphere |
| 10 | -8.64077 | 1.5 | 1.62299 / 58.16 | element 5 |
| 11 | -20.625 | d11 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 252.707 | 9.93041E-05 | 6.93327E-07 | -9.60319E-10 | 1.26366E-10 |
| 7 | -26.9383 | 7.45257E-05 | -8.98532E-08 | 1.6618E-08 | 3.96775E-11 |
| 9 | -0.00314969 | 1.10919E-08 | -5.72024E-10 | 4.69244E-12 | 3.85573E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.34 | mm | 0.157 | printed | table |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.8 | mm | 0.157 | printed | table |
| f_2 | focal length | position 2 | 63.12 | mm | 0.252 | printed | table |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 29.46 | mm | 0.252 | printed | table |
| f_3 | focal length | position 3 | 101.33 | mm | 0.405 | printed | table |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 62.64 | mm | 0.405 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The power of the diffractive layer is 1000 times the small difference of the curvatures of its two
  sides. The last printed digit of these radii changes the focal length by some tenths of a percent,
  so small differences from the printed values are due to rounding.
- The table was read by an AI from the text of the patent and traced before it was taken.
