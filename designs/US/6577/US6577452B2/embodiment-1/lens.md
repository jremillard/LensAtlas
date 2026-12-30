# Zoom lens, 7 elements, 39.898 to 142.5002 mm, f/5.92 to 13.55

- lens: US6577452B2/embodiment-1
- source: US6577452B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.898 to 142.5002
- f_number: 5.92 to 13.55
- half_field_deg: 27.575 to 8.46
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length lens system". It has 7
elements and 3 aspheric surfaces. The focal length is 39.898 to 142.5002 mm at f/5.92 to 13.55, with
a half field of 27.575 to 8.46 degrees. The table gives 3 positions.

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
| 1 | 39.898 | 5.92 | 27.575 | 1.6294 | 14.2924 | 11.2992 |
| 2 | 75.1461 | 9.72 | 15.62 | 6.9543 | 7.0722 | 34.8735 |
| 3 | 142.5002 | 13.55 | 8.46 | 16.0671 | 0.65 | 69.2829 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.0681 | 3.15 | 1.497 / 81.61 | element 1 |
| 2 | -61.415 | 0.8 | 1.79504 / 28.39 | element 2 |
| 3 | -164.91 | d3 | air |  |
| 4 | -15.2863 | 1.2 | 1.834 / 37.17 | element 3 |
| 5 | 34.197 | 3.9 | 1.76182 / 26.52 | element 4 |
| 6 | -121.8747 | 1 | air |  |
| 7 | infinity | 0.95 | air | stop |
| 8 | 23.4343 | 2.1 | 1.5145 / 63.05 | element 5 |
| 9 | -13.2664 | d9 | air | asphere |
| 10 | -39.0983 | 2.2 | 1.68893 / 31.16 | element 6, asphere |
| 11 | -22.2285 | 3.7 | air | asphere |
| 12 | -9.2035 | 1 | 1.755 / 52.32 | element 7 |
| 13 | -44.6504 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0.4723 | 1.309E-04 | 3.7192E-07 | -7.4944E-09 | 3.2574E-10 |
| 10 | 4.6917 | 9.6941E-05 | 5.2325E-08 | 1.6179E-08 | -2.0236E-10 |
| 11 | 5.5 | 5.6189E-05 | 9.8677E-07 | -5.3246E-09 | 4.5028E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.898 | mm | 0.16 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 11.2992 | mm | 0.239388 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 75.1461 | mm | 0.301 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 34.8735 | mm | 0.4508766 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 142.5002 | mm | 0.57 | printed | Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 69.2829 | mm | 0.8550012 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent writes the conic constant as kappa in 1 - kappa c² y²; the table here gives K = kappa -
  1.
- The table was read by an AI from the text of the patent and traced before it was taken.
