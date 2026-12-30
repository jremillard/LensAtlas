# Zoom lens, 9 elements, 4.15403 to 11.13572 mm, f/2.86 to 4.3811

- lens: US7113345B2/example-1
- source: US7113345B2
- example: EXAMPLE 1 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.15403 to 11.13572
- f_number: 2.86 to 4.3811
- half_field_deg: 36.9 to 12.6
- wavelength_um: 0.5876
- reading: AI

## Description

A folded zoom lens by Olympus for a thin digital camera or a phone, 4.15 to 11.14 mm at f/2.9 to
f/4.4. The first element is a prism with a hollow aspheric front face; it turns the light by 90
degrees, so the zoom can lie flat in the camera. Five groups, six aspheric faces.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d14 | d16 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.15403 | 2.86 | 36.9 | 0.93833 | 7.00187 | 7.27169 | 2.40541 | 1.93613 | 1.03 |
| 2 | 6.66603 | 3.5064 | 20.8 | 4.43272 | 3.49024 | 5.3529 | 4.35549 | 1.92168 | 1.03 |
| 3 | 11.13572 | 4.3811 | 12.6 | 6.44034 | 1.54359 | 1.58245 | 7.96689 | 2.02092 | 1.03 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.6616 | 8.365 | 1.84666 / 23.78 | prism that folds the light by 90 degrees, element 1, asphere |
| 2 | infinity | 0.15 | air |  |
| 3 | 11.3272 | 2.5 | 1.834 / 37.16 | element 2, asphere |
| 4 | -28.0035 | d4 | air |  |
| 5 | -6.9944 | 0.8 | 1.7432 / 49.34 | element 3, asphere |
| 6 | 10.3245 | 0.3 | air | asphere |
| 7 | 23.3243 | 1.4 | 1.84666 / 23.78 | element 4 |
| 8 | -22.7503 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 10.6499 | 3.9944 | 1.6935 / 53.21 | element 5, asphere |
| 11 | -8.5314 | 0.15 | air |  |
| 12 | 10.1912 | 2.3583 | 1.58913 / 61.14 | element 6, asphere |
| 13 | -65.3236 | 0.7 | 1.84666 / 23.78 | element 7 |
| 14 | 4.5704 | d14 | air |  |
| 15 | 9.8095 | 2 | 1.48749 / 70.23 | element 8 |
| 16 | -17.4974 | d16 | air |  |
| 17 | 61.3735 | 1.1 | 1.68893 / 31.07 | element 9 |
| 18 | infinity | 0.1 | 1.51633 / 64.14 | optical film or filter |
| 19 | infinity | 0.6 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 | cover glass |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 9.2025E-04 | -1.0055E-05 | 1.0318E-07 |
| 3 | 0 | -4.2567E-04 | 1.3244E-06 | 2.1981E-08 |
| 5 | 0 | 1.2947E-03 | 2.0949E-05 | -1.0244E-06 |
| 6 | 0 | 2.9049E-04 | 4.8291E-05 | -2.0307E-06 |
| 10 | 0 | -9.8018E-04 | -2.1688E-05 | 4.902E-07 |
| 12 | 0 | 3.0365E-04 | 2.885E-05 | 7.8412E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.15403 | mm | 0.0166 | printed | EXAMPLE 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1.03 | mm | 0.03 | printed | EXAMPLE 1 in text.md |
| f_2 | focal length | position 2 | 6.66603 | mm | 0.0267 | printed | EXAMPLE 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1.03 | mm | 0.03 | printed | EXAMPLE 1 in text.md |
| f_3 | focal length | position 3 | 11.13572 | mm | 0.0445 | printed | EXAMPLE 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 1.03 | mm | 0.03 | printed | EXAMPLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The prism in the front group folds the light by 90 degrees. It is drawn here as a straight block
  of glass, as in the table.
- The half fields are the printed ones "with the distortion taken into account", for an image height
  of 2.5 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
