# Retrofocus wide-angle lens, 12 elements, 1 mm, f/3.5

- lens: US5805349A/embodiment-3
- source: US5805349A
- example: Third Embodiment in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.0136
- f_number: 3.5
- half_field_deg: 52.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nikon Corporation from the patent "Retrofocus type lens". It has 12 elements and 1
aspheric surface. The focal length is 1 to 1.0136 mm at f/3.5, with a half field of 52.9 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d9 | d14 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | infinity | 3.5 | 52.9 | 0.74209 | 0.14925 | 2.30931 |
| 2 | 1.0033 | 39.5977 | not given | not given | 0.71751 | 0.13696 | 2.345994 |
| 3 | 1.0136 | 9.6147 | not given | not given | 0.64273 | 0.09957 | 2.458152 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.2706 | 0.1269 | 1.840421 / 43.35 | element 1 |
| 2 | 0.7073 | 0.7463 | air | asphere |
| 3 | -4.9654 | 0.1194 | 1.804109 / 46.54 | element 2 |
| 4 | 1.0339 | 0.4478 | 1.5168 / 64.1 | element 3 |
| 5 | -9.0659 | 0.0384 | air |  |
| 6 | 178.7856 | 0.1343 | 1.772789 / 49.45 | element 4 |
| 7 | 4.0967 | 0.2228 | air |  |
| 8 | 2.4144 | 0.3358 | 1.79504 / 28.56 | element 5 |
| 9 | -4.1672 | d9 | air |  |
| 10 | 3.7092 | 0.1642 | 1.4645 / 65.77 | element 6 |
| 11 | -2.1747 | 0.0075 | air |  |
| 12 | 1.6014 | 0.3731 | 1.4645 / 65.77 | element 7 |
| 13 | -1.2749 | 0.1493 | 1.840421 / 43.35 | element 8 |
| 14 | 37.3311 | d14 | air |  |
| 15 | infinity | 0.1119 | air | stop |
| 16 | 7.1753 | 0.3731 | 1.840421 / 43.35 | element 9 |
| 17 | 1.0679 | 0.2985 | 1.51823 / 58.9 | element 10 |
| 18 | -1.5358 | 0.0075 | air |  |
| 19 | -25.2282 | 0.0746 | 1.80384 / 33.86 | element 11 |
| 20 | 0.9805 | 0.403 | 1.48749 / 70.41 | element 12 |
| 21 | -1.5409 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.5237 | -8.9363E-02 | 4.7092E-02 | -6.2202E-02 | -9.4576E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Third Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 2.30931 | mm | 0.004 | printed | Third Embodiment in text.md |
| magnification_2 | magnification | position 2 | -0.025 |  | 0.0004 | printed | Third Embodiment in text.md |
| magnification_3 | magnification | position 3 | -0.1 |  | 0.0006 | printed | Third Embodiment in text.md |
| image_2 | image distance from the last surface | position 2 | 2.34617 | mm | 0.003 | printed | Third Embodiment in text.md |
| image_3 | image distance from the last surface | position 3 | 2.45835 | mm | 0.003 | printed | Third Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths for the focal length 1. They are kept here, read as mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
