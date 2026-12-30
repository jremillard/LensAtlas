# Zoom lens, 12 elements, 17.259 to 34 mm, f/3.6 to 4.63

- lens: US6441967B2/example-1
- source: US6441967B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 17.259 to 34
- f_number: 3.6 to 4.63
- half_field_deg: 50.895 to 32.975
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 12 elements and 1
aspheric surface. The focal length is 17.259 to 34 mm at f/3.6 to 4.63, with a half field of 50.895
to 32.975 degrees. The table gives 6 positions.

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
| 1 | 18.5 | infinity | 3.6 | 50.895 | 28.43082 | 5.19765 | 38.4796 |
| 2 | 25 | infinity | 4.13 | 41.89 | 12.78091 | 5.19765 | 46.68786 |
| 3 | 34 | infinity | 4.63 | 32.975 | 0.99036 | 5.19765 | 58.05315 |
| 4 | 17.259 | 194.2919 | not given | not given | 32.39782 | 1.23064 | 38.4796 |
| 5 | 23.063 | 201.7339 | not given | not given | 16.60395 | 1.37461 | 46.68786 |
| 6 | 30.662 | 202.1591 | not given | not given | 4.97107 | 1.21693 | 58.05315 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.8647 | 2.5 | 1.794997 / 45.3 | element 1 |
| 2 | 19.4698 | 7 | air |  |
| 3 | 44.6225 | 0.1 | 1.50625 / 55.63 | element 2, asphere |
| 4 | 28.5637 | 2 | 1.794997 / 45.3 | element 3 |
| 5 | 22.175 | 8.2 | air |  |
| 6 | -121.0976 | 1.7 | 1.744 / 44.79 | element 4 |
| 7 | 49.6768 | 6.8 | air |  |
| 8 | 58.0531 | 4.5 | 1.79504 / 28.56 | element 5 |
| 9 | -148.4701 | d9 | air |  |
| 10 | 51.4552 | 1 | 1.788 / 47.38 | element 6 |
| 11 | 22.8785 | 3.8 | 1.50137 / 56.41 | element 7 |
| 12 | -55.6169 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 17.6455 | 14.2 | 1.53996 / 59.47 | element 8 |
| 15 | -26.1699 | 1.3 | 1.794997 / 45.3 | element 9 |
| 16 | 30.7167 | 0.7 | air |  |
| 17 | 78.5727 | 1.3 | 1.834 / 37.35 | element 10 |
| 18 | 14.0744 | 5.3 | 1.49782 / 82.52 | element 11 |
| 19 | -23.1281 | 0.1 | air |  |
| 20 | 162.2331 | 1.6 | 1.53996 / 59.47 | element 12 |
| 21 | -162.2331 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 4.5041 | 7.1298E-06 | -2.1091E-09 | 3.335E-11 | -2.4539E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | Example 1, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.4796 | mm | 0.111 | printed | Example 1, in text.md |
| f_2 | focal length | position 2 | 25 | mm | 0.1 | printed | Example 1, in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 46.68786 | mm | 0.15 | printed | Example 1, in text.md |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | Example 1, in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 58.05315 | mm | 0.204 | printed | Example 1, in text.md |
| bf_4 | paraxial image from the last surface | position 4 | 38.4796 | mm | 0.006 | printed | Example 1, in text.md |
| bf_5 | paraxial image from the last surface | position 5 | 46.68786 | mm | 0.006 | printed | Example 1, in text.md |
| bf_6 | paraxial image from the last surface | position 6 | 58.05315 | mm | 0.006 | printed | Example 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
