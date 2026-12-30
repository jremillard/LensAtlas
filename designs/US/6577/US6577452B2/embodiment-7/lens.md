# Zoom lens, 7 elements, 39.9005 to 142.503 mm, f/5.9 to 13.54

- lens: US6577452B2/embodiment-7
- source: US6577452B2
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.9005 to 142.503
- f_number: 5.9 to 13.54
- half_field_deg: 27.595 to 8.48
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length lens system". It has 7
elements and 3 aspheric surfaces. The focal length is 39.9005 to 142.503 mm at f/5.9 to 13.54, with
a half field of 27.595 to 8.48 degrees. The table gives 3 positions.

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
| 1 | 39.9005 | 5.9 | 27.595 | 1.6571 | 14.3152 | 11.3188 |
| 2 | 90.3897 | 10.66 | 13.145 | 10.3996 | 5.1803 | 42.6444 |
| 3 | 142.503 | 13.54 | 8.48 | 16.9302 | 0.8 | 68.3712 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.9925 | 3.15 | 1.497 / 81.61 | element 1 |
| 2 | -73.4054 | 0.8 | 1.79504 / 28.39 | element 2 |
| 3 | -276.2215 | d3 | air |  |
| 4 | -15.6725 | 1.2 | 1.83481 / 42.72 | element 3 |
| 5 | 75.6936 | 3.9 | 1.6727 / 32.11 | element 4 |
| 6 | -108.8275 | 1 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 22.092 | 2 | 1.5145 / 63.05 | element 5 |
| 9 | -13.9008 | d9 | air | asphere |
| 10 | -51.4302 | 2.05 | 1.68893 / 31.16 | element 6, asphere |
| 11 | -25.8433 | 3.8 | air | asphere |
| 12 | -9.3062 | 1 | 1.755 / 52.32 | element 7 |
| 13 | -46.9466 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 6.6803 | 4.0315E-04 | 1.0347E-05 | -2.4086E-07 | 2.5207E-08 |
| 10 | 1.8125 | 6.4074E-05 | 3.3946E-06 | -8.6584E-08 | 6.9267E-10 |
| 11 | -1.1002 | -3.8958E-05 | 3.6217E-06 | -8.4095E-08 | 4.8008E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.9005 | mm | 0.16 | printed | Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 11.3188 | mm | 0.239403 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 90.3897 | mm | 0.362 | printed | Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 42.6444 | mm | 0.5423382 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 142.503 | mm | 0.57 | printed | Embodiment 7 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 68.3712 | mm | 0.855018 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent writes the conic constant as kappa in 1 - kappa c² y²; the table here gives K = kappa -
  1.
- The table was read by an AI from the text of the patent and traced before it was taken.
