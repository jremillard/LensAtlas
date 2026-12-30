# Zoom lens, 10 elements, 1 to 2.86677 mm, f/2.4 to 3.688

- lens: US6124984A/embodiment-6
- source: US6124984A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.86677
- f_number: 2.4 to 3.688
- half_field_deg: 32.13 to 11.33
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical zoom lens system".
It has 10 elements and 1 aspheric surface. The focal length is 1 to 2.86677 mm at f/2.4 to 3.688,
with a half field of 32.13 to 11.33 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.4 | 32.13 | 3.34451 | 0.5059 | 0.472 |
| 2 | 1.68634 | 2.878 | 19.43 | 1.57013 | 1.45846 | 0.473 |
| 3 | 2.86677 | 3.688 | 11.33 | 0.5056 | 3.09677 | 0.473 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.7457 | 0.1855 | 1.8061 / 33.27 | element 1 |
| 2 | 1.467 | 0.4806 | air |  |
| 3 | -6.8997 | 0.1686 | 1.5168 / 64.2 | element 2 |
| 4 | 1.3998 | 0.5059 | 1.84666 / 23.78 | element 3 |
| 5 | 3.3776 | d5 | air |  |
| 6 | infinity | 0.1686 | air | stop |
| 7 | 5.4012 | 0.3035 | 1.8061 / 33.27 | element 4 |
| 8 | -30.2602 | 0.0169 | air |  |
| 9 | 1.5945 | 0.8432 | 1.67003 / 47.19 | element 5 |
| 10 | -2.142 | 0.6661 | 1.84666 / 23.78 | element 6 |
| 11 | 1.3151 | 0.2024 | air |  |
| 12 | -288.0907 | 0.2951 | 1.80518 / 25.46 | element 7 |
| 13 | -5.2404 | 0.1349 | air |  |
| 14 | 2.0334 | 0.3879 | 1.835 / 42.97 | element 8 |
| 15 | 10.7212 | d15 | air |  |
| 16 | 18.7674 | 0.3204 | 1.66547 / 55.18 | element 9 |
| 17 | -3.7127 | 0.1686 | air | asphere |
| 18 | infinity | 0.6239 | 1.5168 / 64.1 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | 6.23627E-02 | -2.09E-02 | 7.1949E-02 | -7.19555E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.472 | mm | 0.006 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 1.68634 | mm | 0.00675 | printed | Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.473 | mm | 0.01011804 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 2.86677 | mm | 0.0115 | printed | Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.473 | mm | 0.01720062 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
