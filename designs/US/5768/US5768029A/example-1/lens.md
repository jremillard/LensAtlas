# Zoom lens, 10 elements, 25.1 to 99.9 mm, f/4.52 to 5.6

- lens: US5768029A/example-1
- source: US5768029A
- example: Example 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.1 to 99.9
- f_number: 4.52 to 5.6
- half_field_deg: 35.98 to 9.46
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for a 35 mm single-lens reflex camera, 25.1 to 99.9 mm. The groups are
positive, negative, positive and positive; all of them move. Two surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 25.1 | 4.52 | 35.98 | 1.0709 | 26.6226 | 5.4703 | 31.983 |
| 2 | 50 | 5.1 | 18.52 | 11.5645 | 10.9719 | 2.2374 | 47.513 |
| 3 | 99.9 | 5.6 | 9.46 | 26.3321 | 1.4517 | 0.9673 | 64.991 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.4439 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 39.2527 | 5.924 | 1.72916 / 54.68 | element 2 |
| 3 | 2220.0625 | d3 | air |  |
| 4 | 2485.2879 | 1.2 | 1.7725 / 49.6 | element 3 |
| 5 | 18.2763 | 6.573 | air |  |
| 6 | -32.8877 | 1.2 | 1.7725 / 49.6 | element 4 |
| 7 | 88.2173 | 0.2 | air |  |
| 8 | 45.9271 | 2.903 | 1.84666 / 23.78 | element 5 |
| 9 | -93.1287 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 28.9392 | 3.075 | 1.51633 / 64.15 | element 6, asphere |
| 12 | -102.6988 | 0.2 | air |  |
| 13 | 20.1059 | 2.892 | 1.48749 / 70.21 | element 7 |
| 14 | 95.0748 | 2.884 | air |  |
| 15 | -22.525 | 1.2 | 1.84666 / 23.78 | element 8 |
| 16 | -84.5711 | d16 | air |  |
| 17 | 32.9624 | 3.288 | 1.65844 / 50.86 | element 9 |
| 18 | -47.3011 | 5.535 | air |  |
| 19 | 158.6571 | 1.2 | 1.7725 / 49.6 | element 10, asphere |
| 20 | 29.7141 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 1.7242E-05 | 4.033E-08 | 3.7834E-10 | 1.6198E-14 |
| 19 | 0 | -6.0612E-05 | -2.2036E-07 | 1.1638E-09 | -9.5002E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.1 | mm | 0.1 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 31.983 | mm | 0.1506 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 47.513 | mm | 0.3 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 99.9 | mm | 0.4 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 64.991 | mm | 0.5994 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the aspheric terms of surface 19 all without a minus sign. With them the lens is
  far from sharp at all positions (spherical aberration 5 to 35 mm). In the other three examples A4,
  A6 and one higher term of this lens are negative; with minus signs for A4, A6 and A10 the lens is
  sharp at all three positions. The signs were lost; read that way.
- The diagonal of the picture is 34.6 mm (told in the text).
- The table was read by an AI from the text of the patent and traced before it was taken.
