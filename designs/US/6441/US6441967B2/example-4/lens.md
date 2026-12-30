# Zoom lens, 12 elements, 17.34 to 34 mm, f/3.6 to 4.6

- lens: US6441967B2/example-4
- source: US6441967B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 17.34 to 34
- f_number: 3.6 to 4.6
- half_field_deg: 50.865 to 32.89
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 12 elements and 1
aspheric surface. The focal length is 17.34 to 34 mm at f/3.6 to 4.6, with a half field of 50.865 to
32.89 degrees. The table gives 6 positions.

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

| position | focal length | object distance | F-number | half field (deg) | d9 | d12 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | infinity | 3.6 | 50.865 | 28.2173 | 4.66091 | 38.05589 |
| 2 | 25 | infinity | 4.11 | 41.74 | 12.64142 | 4.66091 | 46.2328 |
| 3 | 34 | infinity | 4.6 | 32.89 | 0.90665 | 4.66091 | 57.55468 |
| 4 | 17.34 | 214.6659 | not given | not given | 31.86189 | 1.01632 | 38.05589 |
| 5 | 23.194 | 222.065 | not given | not given | 16.13954 | 1.16279 | 46.2328 |
| 6 | 30.892 | 222.4779 | not given | not given | 4.53625 | 1.03131 | 57.55468 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.8043 | 2.5 | 1.796681 / 45.37 | element 1 |
| 2 | 20.5967 | 6.3 | air |  |
| 3 | 44.5105 | 0.1 | 1.49521 / 56.34 | element 2, asphere |
| 4 | 29.6 | 2 | 1.796681 / 45.37 | element 3 |
| 5 | 22.7782 | 8.1 | air |  |
| 6 | -139.6787 | 1.7 | 1.744 / 45 | element 4 |
| 7 | 39.1541 | 7.6 | air |  |
| 8 | 55.9871 | 4.8 | 1.79504 / 28.56 | element 5 |
| 9 | -162.7617 | d9 | air |  |
| 10 | 51.5917 | 1 | 1.796681 / 45.37 | element 6 |
| 11 | 22.0212 | 3.8 | 1.51454 / 54.55 | element 7 |
| 12 | -54.5308 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 17.9342 | 15 | 1.51823 / 58.9 | element 8 |
| 15 | -23.2318 | 1.3 | 1.744 / 45 | element 9 |
| 16 | 31.1387 | 0.7 | air |  |
| 17 | 110.7867 | 1.3 | 1.834 / 37.35 | element 10 |
| 18 | 14.8278 | 5.3 | 1.49782 / 82.52 | element 11 |
| 19 | -20.6243 | 0.1 | air |  |
| 20 | 106.7115 | 1.8 | 1.53996 / 59.6 | element 12 |
| 21 | -746.1291 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 3.9067 | 6.7327E-06 | 5.3559E-09 | 1.0649E-11 | 3.9282E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | Example 4, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.05589 | mm | 0.111 | printed | Example 4, in text.md |
| f_2 | focal length | position 2 | 25 | mm | 0.1 | printed | Example 4, in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 46.2328 | mm | 0.15 | printed | Example 4, in text.md |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | Example 4, in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 57.55468 | mm | 0.204 | printed | Example 4, in text.md |
| bf_4 | paraxial image from the last surface | position 4 | 38.05589 | mm | 0.006 | printed | Example 4, in text.md |
| bf_5 | paraxial image from the last surface | position 5 | 46.2328 | mm | 0.006 | printed | Example 4, in text.md |
| bf_6 | paraxial image from the last surface | position 6 | 57.55468 | mm | 0.006 | printed | Example 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
