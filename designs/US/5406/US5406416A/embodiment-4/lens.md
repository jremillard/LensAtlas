# Zoom lens, 11 elements, 28.8 to 87 mm, f/3.6 to 8.2

- lens: US5406416A/embodiment-4
- source: US5406416A
- example: Embodiment 4, table 4 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 87
- f_number: 3.6 to 8.2
- half_field_deg: 37.5 to 13.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Wideangle-range-covering zoom lens". It has 11
elements and 1 aspheric surface. The focal length is 28.8 to 87 mm at f/3.6 to 8.2, with a half
field of 37.5 to 13.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d18 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.6 | 37.5 | 13.4338 | 0.7336 | 12.4373 | 9.5608 |
| 2 | 50 | 5.6 | 23.15 | 7.4338 | 5.7336 | 4.8812 | 29.7884 |
| 3 | 87 | 8.2 | 13.8 | 1.9338 | 11.2336 | 0.4062 | 59.9849 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.4213 | 1.5 | 1.80411 / 46.54 | element 1 |
| 2 | 12.9979 | 3.2 | air |  |
| 3 | 15.9272 | 2.4 | 1.80518 / 25.35 | element 2, asphere |
| 4 | 22.1922 | d4 | air |  |
| 5 | 42.6658 | 1.4 | 1.79668 / 45.37 | element 3 |
| 6 | 936.289 | 0.1 | air |  |
| 7 | 14.5731 | 2.5 | 1.64 / 60.03 | element 4 |
| 8 | 33.1658 | 0.6 | air |  |
| 9 | 47.7955 | 1 | 1.80518 / 25.41 | element 5 |
| 10 | 16.1864 | 1.8 | air |  |
| 11 | -32.8802 | 1.4 | 1.64 / 60.03 | element 6 |
| 12 | -20.0007 | d12 | air |  |
| 13 | infinity | 2.1 | air | stop |
| 14 | 243.3206 | 3.3 | 1.56883 / 56.05 | element 7 |
| 15 | -8.0725 | 1 | 1.806 / 40.62 | element 8 |
| 16 | -14.5159 | 1.1 | air |  |
| 17 | -8.4754 | 1.6 | 1.74443 / 49.52 | element 9 |
| 18 | -9.1758 | d18 | air |  |
| 19 | -23.6428 | 2 | 1.80518 / 25.41 | element 10 |
| 20 | -15.681 | 3.5 | air |  |
| 21 | -14.8023 | 1.2 | 1.80454 / 39.61 | element 11 |
| 22 | -217.9083 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.264E-07 | -7.078E-09 | -2.289E-10 | 1.817E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 4, table 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.5608 | mm | 0.1728 | printed | Embodiment 4, table 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 4, table 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 29.7884 | mm | 0.3 | printed | Embodiment 4, table 4 in text.md |
| f_3 | focal length | position 3 | 87 | mm | 0.348 | printed | Embodiment 4, table 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 59.9849 | mm | 0.522 | printed | Embodiment 4, table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the field angle at 28.8 mm is printed as 65.0 degrees and taken as 75.0. The
  other examples have 74.6 to 75.0 degrees at this focal length, and 65.0 would give a smaller
  picture than at 50 mm.
- The patent counts two surfaces as number 8; here the numbers behind the first of them are one
  higher.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.024 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
