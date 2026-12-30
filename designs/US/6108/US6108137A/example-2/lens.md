# Zoom lens for a compact camera, 7 elements, 23.1 to 43.65 mm, f/3.7

- lens: US6108137A/example-2
- source: US6108137A
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 23.1 to 43.65
- f_number: 3.7
- half_field_deg: 37.59 to 21.115
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon for a compact camera, with three groups (positive, positive, negative) that all
move. 7 elements, 2 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 23.1 | 3.7 | 37.59 | 1.2009 | 6.5334 | 6.4276 |
| 2 | 28 | 3.7 | 31.455 | 3.063 | 4.6433 | 10.2266 |
| 3 | 35 | 3.7 | 25.76 | 4.4126 | 2.727 | 15.9475 |
| 4 | 43.65 | 3.7 | 21.115 | 5.4909 | 1.1237 | 23.0092 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.9278 | 0.9 | 1.83400 / 37.35 | element 1 |
| 2 | -31.4473 | 0.1 | air |  |
| 3 | 18.145 | 3.05 | 1.48749 / 70.45 | element 2 |
| 4 | -27.4423 | d4 | air |  |
| 5 | infinity | 2.226 | air | stop |
| 6 | -10.3613 | 3 | 1.62041 / 60.35 | element 3 |
| 7 | -20.9447 | 0.75 | air |  |
| 8 | 30.5367 | 1.5 | 1.80518 / 25.46 | element 4 |
| 9 | 14.5636 | 3.8 | 1.69680 / 55.48 | element 5 |
| 10 | -14.3256 | d10 | air | asphere |
| 11 | -28.9565 | 2 | 1.80518 / 25.46 | element 6, asphere |
| 12 | -23.0685 | 2.25 | air |  |
| 13 | -10.737 | 0.9 | 1.69680 / 55.48 | element 7 |
| 14 | 133.4647 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 1.5603 | 1.78012E-04 | 6.8221E-07 | 3.37043E-10 | 8.14521E-11 |
| 11 | 2.7882 | 1.06766E-04 | 1.96526E-07 | -1.98577E-09 | 4.289E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.1 | mm | 0.0924 | printed | Tables 2a to 2c in text.md |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | Tables 2a to 2c in text.md |
| f_3 | focal length | position 3 | 35 | mm | 0.14 | printed | Tables 2a to 2c in text.md |
| f_4 | focal length | position 4 | 43.65 | mm | 0.1746 | printed | Tables 2a to 2c in text.md |
| bf_1 | back focal distance | position 1 | 6.4276 | mm | 0.02 | printed | Tables 2a to 2c in text.md |
| bf_2 | back focal distance | position 2 | 10.2266 | mm | 0.02 | printed | Tables 2a to 2c in text.md |
| bf_3 | back focal distance | position 3 | 15.9475 | mm | 0.02 | printed | Tables 2a to 2c in text.md |
| bf_4 | back focal distance | position 4 | 23.0092 | mm | 0.023 | printed | Tables 2a to 2c in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 2.494 for the space behind the stop, the number of examples 5 and 9. Here it is
  2.226, calculated: with this one number all four printed focal lengths and all four image
  distances follow to 0.01 mm (as printed the image distance is off by up to 0.35 mm).
- The patent prints 3.5603 for kappa of surface 10. It is 2.5603 (K = 1.5603): only then the lens is
  sharp at the edge of the aperture and over the field.
- Example 3 of the patent is this lens with the spaces of other positions. It gets no file of its
  own.
- The table was read by an AI from the text of the patent and traced before it was taken.
