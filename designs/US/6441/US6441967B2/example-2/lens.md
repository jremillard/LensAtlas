# Zoom lens, 12 elements, 17.229 to 34.00123 mm, f/3.59 to 4.62

- lens: US6441967B2/example-2
- source: US6441967B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 17.229 to 34.00123
- f_number: 3.59 to 4.62
- half_field_deg: 50.92 to 32.965
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 12 elements and 1
aspheric surface. The focal length is 17.229 to 34.00123 mm at f/3.59 to 4.62, with a half field of
50.92 to 32.965 degrees. The table gives 6 positions.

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
| 1 | 18.50037 | infinity | 3.59 | 50.92 | 28.42071 | 5.16566 | 38.29481 |
| 2 | 25.00067 | infinity | 4.12 | 41.885 | 12.78191 | 5.16566 | 46.49762 |
| 3 | 34.00123 | infinity | 4.62 | 32.965 | 0.99974 | 5.16566 | 57.85554 |
| 4 | 17.229 | 187.8488 | not given | not given | 32.42986 | 1.15651 | 38.29481 |
| 5 | 23.034 | 195.2848 | not given | not given | 16.6059 | 1.34167 | 46.49762 |
| 6 | 30.627 | 195.7094 | not given | not given | 4.95936 | 1.20604 | 57.85554 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.7591 | 2.5 | 1.794997 | element 1 |
| 2 | 19.409 | 7 | air |  |
| 3 | 44.2666 | 0.1 | 1.50625 / 55.63 | element 2, asphere |
| 4 | 28.8114 | 2 | 1.794997 / 45.3 | element 3 |
| 5 | 22.1978 | 8.2 | air |  |
| 6 | -121.5705 | 1.7 | 1.744 / 44.79 | element 4 |
| 7 | 49.845 | 6.8 | air |  |
| 8 | 58.0463 | 4.5 | 1.79504 / 28.56 | element 5 |
| 9 | -149.1721 | d9 | air |  |
| 10 | 51.029 | 1 | 1.788 / 47.38 | element 6 |
| 11 | 23.0254 | 3.8 | 1.50137 / 56.41 | element 7 |
| 12 | -54.9749 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 17.6537 | 14.2 | 1.53996 / 59.47 | element 8 |
| 15 | -27.2848 | 1.3 | 1.794997 / 45.3 | element 9 |
| 16 | 32.2874 | 0.7 | air |  |
| 17 | 110.4491 | 1.3 | 1.834 / 37.35 | element 10 |
| 18 | 14.0339 | 5.3 | 1.49782 / 82.52 | element 11 |
| 19 | -23.3591 | 0.1 | air |  |
| 20 | 138.2833 | 1.6 | 1.53996 / 59.47 | element 12 |
| 21 | -138.2833 | d21 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 4.435 | 7.1876E-06 | -3.6412E-09 | 3.9918E-11 | -3.3225E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.50037 | mm | 0.074 | printed | Example 2, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.29481 | mm | 0.11100222 | printed | Example 2, in text.md |
| f_2 | focal length | position 2 | 25.00067 | mm | 0.1 | printed | Example 2, in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 46.49762 | mm | 0.15000402 | printed | Example 2, in text.md |
| f_3 | focal length | position 3 | 34.00123 | mm | 0.136 | printed | Example 2, in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 57.85554 | mm | 0.20400738 | printed | Example 2, in text.md |
| bf_4 | paraxial image from the last surface | position 4 | 38.29481 | mm | 0.006 | printed | Example 2, in text.md |
| bf_5 | paraxial image from the last surface | position 5 | 46.49762 | mm | 0.006 | printed | Example 2, in text.md |
| bf_6 | paraxial image from the last surface | position 6 | 57.85554 | mm | 0.006 | printed | Example 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
