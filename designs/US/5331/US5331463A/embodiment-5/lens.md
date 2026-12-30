# Zoom lens, 16 elements, 29.51 to 131 mm, f/4.5 to 8.25

- lens: US5331463A/embodiment-5
- source: US5331463A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.51 to 131
- f_number: 4.5 to 8.25
- half_field_deg: 36.24 to 9.38
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide angle zoom lens system". It has 16
elements and 1 aspheric surface. The focal length is 29.51 to 131 mm at f/4.5 to 8.25, with a half
field of 36.24 to 9.38 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 | d26 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29.51 | 4.5 | 36.24 | 1.46 | 0.766 | 4.073 | 15.086 | 8.916852 |
| 2 | 62.5 | not given | not given | 1.46 | 17.061 | 3.798 | 6.568 | 33.16089 |
| 3 | 131 | 8.25 | 9.38 | 1.46 | 22.292 | 3.63 | 1.369 | 87.10234 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 147.7015 | 0.85 | 1.741 / 52.68 | element 1 |
| 2 | 39.8775 | 6.9732 | air |  |
| 3 | 34.9579 | 4.44 | 1.53172 / 48.9 | element 2 |
| 4 | -509.1641 | d4 | air |  |
| 5 | -55.5614 | 0.86 | 1.834 / 37.16 | element 3 |
| 6 | 38.7196 | 0.3489 | air |  |
| 7 | 45.0582 | 3.61 | 1.65844 / 50.86 | element 4 |
| 8 | -134.9701 | 0.12 | air |  |
| 9 | 36.387 | 4.46 | 1.50137 / 56.4 | element 5 |
| 10 | -55.529 | d10 | air |  |
| 11 | -74.3691 | 0.55 | 1.7859 / 44.18 | element 6 |
| 12 | 15.5103 | 0.7341 | air |  |
| 13 | 24.6834 | 2.66 | 1.7847 / 26.22 | element 7 |
| 14 | -63.3984 | d14 | air |  |
| 15 | -13.9591 | 0.9163 | 1.6583 / 53.44 | element 8 |
| 16 | -16.2221 | 4.3715 | air |  |
| 17 | infinity | 3.308 | air | stop |
| 18 | -77.7267 | 1.71 | 1.6668 / 33.04 | element 9 |
| 19 | -56.344 | 0.14 | air |  |
| 20 | -322.6649 | 2.33 | 1.50137 / 56.4 | element 10 |
| 21 | -24.8971 | 0.12 | air |  |
| 22 | 74.2271 | 0.53 | 1.80518 / 25.43 | element 11 |
| 23 | 17.1956 | 5.1 | 1.60311 / 60.7 | element 12 |
| 24 | -24.418 | 1.049 | air |  |
| 25 | -20.8299 | 0.88 | 1.7725 / 49.66 | element 13 |
| 26 | -22.2142 | d26 | air |  |
| 27 | -50.1298 | 3.2 | 1.78472 / 25.71 | element 14 |
| 28 | -21.5995 | 2.3876 | air |  |
| 29 | -14.9318 | 0.45 | 1.52492 / 51.77 | element 15, asphere |
| 30 | -15.1591 | 1.19 | 1.7725 / 49.66 | element 16 |
| 31 | 52.787 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 29 | 0 | 4.5142E-05 | 1.5406E-07 | -5.8035E-10 | 4.2319E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.51 | mm | 0.118 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 62.5 | mm | 0.25 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space d_12 is printed as "0.734I" and read as 0.7341.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.01 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
