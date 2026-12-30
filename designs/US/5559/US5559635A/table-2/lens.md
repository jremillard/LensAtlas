# Zoom lens, 8 elements, 28.8 to 68 mm, f/3.44 to 4.57

- lens: US5559635A/table-2
- source: US5559635A
- example: Table 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 68
- f_number: 3.44 to 4.57
- half_field_deg: 36.85 to 17.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system capable of correcting image
position". It has 8 elements and 1 aspheric surface. The focal length is 28.8 to 68 mm at f/3.44 to
4.57, with a half field of 36.85 to 17.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d18 | d19 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.44 | 36.85 | 40.647 | -0.21 | 41.1 |
| 2 | 50 | not given | not given | 11.428 | 8.8 | 48.588 |
| 3 | 68 | 4.57 | 17.6 | 0.921 | 11.8 | 59.596 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.5168 / 64.12 | plate |
| 2 | infinity | 0.7 | air |  |
| 3 | 166.62 | 1.8 | 1.77279 / 49.44 | element 1 |
| 4 | 22.658 | 5.8 | air |  |
| 5 | 66.081 | 2 | 1.50137 / 56.46 | element 2, asphere |
| 6 | 27.945 | 4.1 | air |  |
| 7 | 33.728 | 5.4 | 1.68893 / 31.15 | element 3 |
| 8 | 167.208 | d8 | air |  |
| 9 | infinity | 0.75 | air | stop |
| 10 | 42.441 | 4 | 1.48749 / 70.24 | element 4 |
| 11 | -102.151 | 0.1 | air |  |
| 12 | 45.311 | 3.1 | 1.48749 / 70.24 | element 5 |
| 13 | 169.942 | 1 | air |  |
| 14 | 18.696 | 5.5 | 1.4645 / 65.79 | element 6 |
| 15 | -78.099 | 7.1 | 1.80384 / 33.89 | element 7 |
| 16 | 16.734 | 2.6 | air |  |
| 17 | 284.772 | 3 | 1.56732 / 42.69 | element 8 |
| 18 | -33.969 | d18 | air |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 7.869E-06 | 5.53E-09 | 1.571E-11 | 5.093E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Table 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 41.1 | mm | 0.1728 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Table 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 48.588 | mm | 0.3 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | Table 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 59.596 | mm | 0.408 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The plane rows without glass are diaphragms.
- The radius of surface 6 is printed as 87.945. Used here: 27.945. With it the element is the
  negative meniscus that the text describes, and all three focal lengths and image distances fit
  within 0.02 %; as printed they are up to 45 % off.
- The table was read by an AI from the text of the patent and traced before it was taken.
