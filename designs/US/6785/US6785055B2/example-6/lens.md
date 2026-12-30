# Zoom lens, 11 elements, 32.5 to 43.982 mm, f/3 to 2.94

- lens: US6785055B2/example-6
- source: US6785055B2
- example: Example 6 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 32.5 to 43.982
- f_number: 3 to 2.94
- half_field_deg: 16.8 to 22.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co. Ltd. from the patent "Zoom lens system". It has 11 elements and 1
aspheric surface. The focal length is 32.5 to 43.982 mm at f/3 to 2.94, with a half field of 16.8 to
22.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d7 | d9 | d12 | d17 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 43.982 | 3 | 16.8 | 4 | 0.7 | 13 | 6 | 9.7 | 0.591 |
| 2 | 37.395 | 2.96 | 19.6 | 6.825 | 3.056 | 7.819 | 11.2 | 4.5 | 0.591 |
| 3 | 32.5 | 2.94 | 22.3 | 9.852 | 4.139 | 3.709 | 15.2 | 0.5 | 0.591 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.423 | 3.5 | 1.5251 / 56.38 | element 1 |
| 2 | 26.005 | 12.7 | air | asphere |
| 3 | -38.275 | 1.6 | 1.5168 / 64.2 | element 2 |
| 4 | 89.42 | d4 | air |  |
| 5 | 321.559 | 6.3 | 1.7725 / 49.77 | element 3 |
| 6 | -27.94 | 1.6 | 1.7552 / 27.53 | element 4 |
| 7 | -47.029 | d7 | air |  |
| 8 | 37.124 | 4.6 | 1.7725 / 49.77 | element 5 |
| 9 | 519.3 | d9 | air |  |
| 10 | infinity | 7.5 | air | stop |
| 11 | -46.283 | 1.5 | 1.48749 / 70.44 | element 6 |
| 12 | 38.554 | d12 | air |  |
| 13 | 648.408 | 4.5 | 1.618 / 63.39 | element 7 |
| 14 | -52.643 | 1.6 | 1.80518 / 25.46 | element 8 |
| 15 | 85.586 | 3 | air |  |
| 16 | -1862.891 | 7 | 1.4931 / 83.58 | element 9 |
| 17 | -34.588 | d17 | air |  |
| 18 | 127.941 | 4.8 | 1.48749 / 70.44 | element 10 |
| 19 | -96.723 | 0.3 | air |  |
| 20 | 51.305 | 5.7 | 1.58913 / 61.25 | element 11 |
| 21 | -456.84 | 11 | air |  |
| 22 | infinity | 25 | 1.5168 / 64.2 | filter or cover plate |
| 23 | infinity | 5 | air |  |
| 24 | infinity | 3 | 1.50847 / 61.19 | filter or cover plate |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1 | 4.0641E-06 | 3.0482E-10 | 6.8891E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 43.982 | mm | 0.176 | printed | Example 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.591 | mm | 0.03 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 37.395 | mm | 0.15 | printed | Example 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.591 | mm | 0.03 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 32.5 | mm | 0.13 | printed | Example 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.591 | mm | 0.03 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints corrected, probably faults of the text and not of the printed page: radius of surface 7:
  -47.029 (the text of the patent has 7.029); radius of surface 11: -46.283 (the text of the patent
  has 6.283); radius of surface 21: -456.84 (the text of the patent has 56.84); distance of surface
  2: 12.7 (the text of the patent has 2.7); d7 at position 3: 4.139 (the text has 4.39). Only with
  these numbers does the lens have the printed powers of its groups (Table 17), the printed focal
  lengths and the printed distance to the image at all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
