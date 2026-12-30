# Zoom lens, 7 elements, 39.9 to 142.4997 mm, f/4.81 to 12.05

- lens: US6577452B2/embodiment-6
- source: US6577452B2
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.9 to 142.4997
- f_number: 4.81 to 12.05
- half_field_deg: 27.61 to 8.43
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length lens system". It has 7
elements and 4 aspheric surfaces. The focal length is 39.9 to 142.4997 mm at f/4.81 to 12.05, with a
half field of 27.61 to 8.43 degrees. The table gives 3 positions.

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
| 1 | 39.9 | 4.81 | 27.61 | 1.3 | 15.2466 | 10.458 |
| 2 | 96.7139 | 9.68 | 12.255 | 9.2905 | 4.65 | 48.2075 |
| 3 | 142.4997 | 12.05 | 8.43 | 15.2593 | 0.8 | 72.3404 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.1152 | 3.05 | 1.497 / 81.61 | element 1 |
| 2 | -38.8093 | 0.8 | 1.64769 / 33.8 | element 2 |
| 3 | -87.9852 | d3 | air |  |
| 4 | -16.0834 | 0.8 | 1.83481 / 42.72 | element 3 |
| 5 | -109.4293 | 2.55 | 1.57501 / 41.49 | element 4 |
| 6 | -25.9862 | 4.25 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 43.0909 | 2.1 | 1.5145 / 63.05 | element 5, asphere |
| 9 | -17.4891 | d9 | air | asphere |
| 10 | -98.1684 | 2.5 | 1.68893 / 31.16 | element 6, asphere |
| 11 | -27.5042 | 3.55 | air | asphere |
| 12 | -11.2732 | 1 | 1.804 / 46.58 | element 7 |
| 13 | -172.7671 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 3.2765 | 3.8346E-05 | 2.0445E-06 | -9.3991E-08 | 1.9801E-09 |
| 9 | -1.1783 | 5.3079E-05 | 2.6706E-06 | -1.342E-07 | 2.7919E-09 |
| 10 | -8.5543 | 4.4155E-05 | 1.2498E-06 | -2.4458E-08 | 1.3426E-10 |
| 11 | -9.0674 | -7.008E-05 | 1.546E-06 | -2.628E-08 | 9.2325E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.9 | mm | 0.16 | printed | Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 10.458 | mm | 0.2394 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 96.7139 | mm | 0.387 | printed | Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 48.2075 | mm | 0.5802834 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 142.4997 | mm | 0.57 | printed | Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 72.3404 | mm | 0.8549982 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent writes the conic constant as kappa in 1 - kappa c² y²; the table here gives K = kappa -
  1.
- The table was read by an AI from the text of the patent and traced before it was taken.
