# Zoom lens, 7 elements, 39.9005 to 142.503 mm, f/5.86 to 13.56

- lens: US6577452B2/embodiment-3
- source: US6577452B2
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.9005 to 142.503
- f_number: 5.86 to 13.56
- half_field_deg: 27.6 to 8.475
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length lens system". It has 7
elements and 3 aspheric surfaces. The focal length is 39.9005 to 142.503 mm at f/5.86 to 13.56, with
a half field of 27.6 to 8.475 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 39.9005 | 5.86 | 27.6 | 1.6584 | 14.1127 | 11.326 |
| 2 | 74.9923 | 9.61 | 15.665 | 7.24 | 6.9757 | 34.5698 |
| 3 | 142.503 | 13.56 | 8.475 | 16.792 | 0.65 | 68.4594 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.9451 | 3.15 | 1.497 / 81.61 | element 1 |
| 2 | -72.427 | 0.8 | 1.79504 / 28.39 | element 2 |
| 3 | -264.0005 | d3 | air |  |
| 4 | -15.6751 | 1.2 | 1.83481 / 42.72 | element 3 |
| 5 | 75.627 | 3.9 | 1.6727 / 32.11 | element 4 |
| 6 | -101.0923 | 1 | air |  |
| 7 | infinity | 0.95 | air | stop |
| 8 | 22.4174 | 2.1 | 1.5145 / 63.05 | element 5 |
| 9 | -13.8917 | d9 | air | asphere |
| 10 | -52.6837 | 2.2 | 1.68893 / 31.16 | element 6, asphere |
| 11 | -26.24 | 3.8 | air | asphere |
| 12 | -9.2997 | 1 | 1.755 / 52.32 | element 7 |
| 13 | -46.8296 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 2.242 | 2.0325E-04 | 1.6085E-06 | -5.5776E-09 | 4.9353E-10 |
| 10 | 4.3324 | 6.1457E-05 | 2.9353E-06 | -6.5818E-08 | 4.6523E-10 |
| 11 | 6 | 4.3238E-06 | 3.4855E-06 | -6.6017E-08 | 3.2782E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.9005 | mm | 0.16 | printed | Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 11.326 | mm | 0.239403 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 74.9923 | mm | 0.3 | printed | Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 34.5698 | mm | 0.4499538 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 142.503 | mm | 0.57 | printed | Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 68.4594 | mm | 0.855018 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: D10 at the middle focal length is printed as 9.6223. With it the focal length
  is 55.8 and the focus 20.4 mm. With 6.9757 both printed values (74.9923 and 34.5698) follow
  exactly. The number was calculated from these two, so its last digits are not the printed ones.
- The patent writes the conic constant as kappa in 1 - kappa c² y²; the table here gives K = kappa -
  1.
- The table was read by an AI from the text of the patent and traced before it was taken.
