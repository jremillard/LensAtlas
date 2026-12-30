# Zoom lens, 8 elements, 39.8988 to 151.9913 mm, f/5.09 to 12.05

- lens: US6271973B1/embodiment-6
- source: US6271973B1
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 39.8988 to 151.9913
- f_number: 5.09 to 12.05
- half_field_deg: 27.235 to 7.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length lens system". It has 8
elements and 3 aspheric surfaces. The focal length is 39.8988 to 151.9913 mm at f/5.09 to 12.05,
with a half field of 27.235 to 7.9 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 39.8988 | 5.09 | 27.235 | 1.3 | 17.1487 | 11.8703 |
| 2 | 60.7218 | 7.15 | 19.045 | 5.7458 | 11.025 | 27.5797 |
| 3 | 98.4069 | 9.84 | 12.075 | 13.9369 | 5.5126 | 50.7532 |
| 4 | 151.9913 | 12.05 | 7.9 | 23.3766 | 0.8 | 75.8184 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.2118 | 3.3 | 1.497 / 81.61 | element 1 |
| 2 | -39.3784 | 0.8 | 1.72825 / 28.31 | element 2 |
| 3 | -77.629 | d3 | air |  |
| 4 | -18.0367 | 0.8 | 1.835 / 42.97 | element 3 |
| 5 | 6.4775 | 3 | 1.8061 / 33.27 | element 4 |
| 6 | -153.6756 | 1 | air |  |
| 7 | infinity | 3.2 | air | stop |
| 8 | 36.6873 | 3.5 | 1.58313 / 59.44 | element 5, asphere |
| 9 | -7.5545 | 0.8 | 1.72825 / 28.31 | element 6 |
| 10 | -12.5499 | d10 | air |  |
| 11 | -121.7774 | 3.65 | 1.68893 / 31.16 | element 7, asphere |
| 12 | -27.3756 | 3.95 | air | asphere |
| 13 | -11.9075 | 1 | 1.755 / 52.32 | element 8 |
| 14 | 1000 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0.5408 | -4.426E-05 | 3.7602E-07 | -4.715E-09 | 2.8538E-10 |
| 11 | 0 | 2.8935E-05 | -5.2001E-07 | 1.3119E-08 | -1.3694E-10 |
| 12 | 0 | -1.4187E-05 | -5.8498E-07 | 1.2158E-08 | -1.3066E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.8988 | mm | 0.16 | printed | Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 11.8703 | mm | 0.2393928 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 60.7218 | mm | 0.243 | printed | Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 27.5797 | mm | 0.3643308 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 98.4069 | mm | 0.394 | printed | Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 50.7532 | mm | 0.5904414 | printed | Embodiment 6 in text.md |
| f_4 | focal length | position 4 | 151.9913 | mm | 0.608 | printed | Embodiment 6 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 75.8184 | mm | 0.9119478 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent repeats this table as example 9, there with index 1.58913 for surface 8, a plus sign at
  radius 9 and C_4 = -1.4187 x 10^-8 for surface 12. The numbers of this table give the printed
  focal lengths and image distances.
- The table was read by an AI from the text of the patent and traced before it was taken.
