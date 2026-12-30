# Projection zoom lens with an image inside, 22 elements, 5.04 to 5.54 mm, f/1.99

- lens: US10247927B2/example-3
- source: US10247927B2
- example: Example 3, in text.md
- type: projection lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.04 to 5.54
- f_number: 1.99
- half_field_deg: 70.7 to 68.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Zoom lens, projection
display device, and imaging apparatus". It has 22 elements with 6 aspheric surfaces. The focal
length is 5.04 to 5.54 mm at f/1.99, with a half field of 70.7 to 68.8 degrees. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 32. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d27 | d29 | d38 | d42 |
|---|---|---|---|---|---|---|---|
| 1 | 5.04 | 1.99 | 70.7 | 8.2 | 34.94 | 11.39 | 2.403678 |
| 2 | 5.54 | 1.99 | 68.8 | 0.52 | 39.83 | 14.19 | 2.399156 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.2047 | 3.6009 | 1.491 / 57.58 | asphere |
| 2 | -124.5765 | 2.7225 | air | asphere |
| 3 | 66.4727 | 2.8997 | 1.7645 / 49.10 |  |
| 4 | 35.1629 | 11.5865 | air |  |
| 5 | 100.0377 | 2.1008 | 1.834 / 37.16 |  |
| 6 | 25.1969 | 12.5444 | air |  |
| 7 | -216.6825 | 1.599 | 1.762 / 40.10 |  |
| 8 | 33.1729 | 11.1134 | air |  |
| 9 | 99.7649 | 4.443 | 1.491 / 57.58 | asphere |
| 10 | 71.2936 | 6.7924 | air | asphere |
| 11 | 704.4005 | 8.4778 | 1.72151 / 29.23 |  |
| 12 | -115.6459 | 1 | air |  |
| 13 | 537.5557 | 7.0492 | 1.71736 / 29.52 |  |
| 14 | -53.7523 | 50.4678 | air |  |
| 15 | 49.1037 | 10.4873 | 1.53775 / 74.70 |  |
| 16 | -54.2567 | 2.9109 | air |  |
| 17 | 73.0565 | 13.0028 | 1.55352 / 71.72 |  |
| 18 | -26.5434 | 1.6458 | 1.80518 / 25.42 |  |
| 19 | 23.9746 | 9.2135 | 1.497 / 81.54 |  |
| 20 | -80.3603 | 12.9439 | air |  |
| 21 | -88.6301 | 5.9991 | 1.491 / 57.58 | asphere |
| 22 | -62.4927 | 1.6533 | air | asphere |
| 23 | 72.6625 | 8.5385 | 1.84666 / 23.78 |  |
| 24 | -98.7668 | 76.2255 | air |  |
| 25 | -122.4794 | 3.0001 | 1.80518 / 25.42 |  |
| 26 | 85.3131 | 16.2028 | 1.58144 / 40.89 |  |
| 27 | -47.7758 | d27 | air |  |
| 28 | 91.07 | 8.8828 | 1.79952 / 42.22 |  |
| 29 | -158.1128 | d29 | air |  |
| 30 | 25.9719 | 4.0286 | 1.83481 / 42.72 |  |
| 31 | 105.0397 | 0.697 | air |  |
| 32 | 141.6537 | 2.8096 | 1.74 / 28.30 |  |
| 33 | 17.78 | 8.5765 | air |  |
| 34 | -19.2744 | 5.3939 | 1.84666 / 23.78 |  |
| 35 | 154.4601 | 8.31 | 1.53775 / 74.70 |  |
| 36 | -27.8657 | 0.7735 | air |  |
| 37 | 251.837 | 5.8873 | 1.53775 / 74.70 |  |
| 38 | -34.5506 | d38 | air |  |
| 39 | 68.1152 | 12.1778 | 1.89286 / 20.36 |  |
| 40 | -236.278 | 16 | air |  |
| 41 | infinity | 25 | 1.51633 / 64.14 | plane plate |
| 42 | infinity | d42 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.2785844 | 5.1363196E-04 | 1.9282104E-05 | -1.5522586E-06 | 2.763614E-08 | 5.4455296E-10 | -2.8041278E-11 | 1.3564566E-13 | 1.2138635E-14 | -2.1439825E-16 | -1.567964E-18 | 6.8869848E-20 | -2.5420557E-22 | -7.2140822E-24 | 5.9700704E-26 | 0 |
| 2 | -8.2629733 | 8.8351477E-04 | -1.634453E-04 | 3.4467797E-05 | -4.900041E-06 | 4.8327031E-07 | -3.389094E-08 | 1.7228812E-09 | -6.4228135E-11 | 1.7571214E-12 | -3.4864616E-14 | 4.8798865E-16 | -4.5657877E-18 | 2.561603E-20 | -6.5145943E-23 | 0 |
| 9 | 0 | -2.6344945E-20 | -5.1259253E-05 | 1.2923735E-06 | 2.6012112E-07 | -1.657866E-08 | -5.0137089E-10 | 6.3956612E-11 | -4.4717563E-13 | -8.0543093E-14 | 1.8489964E-15 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | -2.6084811E-20 | -3.864996E-05 | 1.903871E-06 | 1.1778594E-07 | -1.2858119E-08 | 7.1975572E-12 | 3.2500074E-11 | -6.6603964E-13 | -2.7238532E-14 | 8.0396695E-16 | 0 | 0 | 0 | 0 | 0 |
| 21 | 0 | -2.0481461E-20 | 3.0436521E-05 | -2.3887286E-06 | -1.8872462E-07 | 2.0081431E-08 | 3.6725933E-10 | -9.9245944E-11 | 5.3803053E-13 | 2.767642E-13 | -4.8429363E-15 | -4.4769733E-16 | 1.0213063E-17 | 4.0826059E-19 | -6.9298633E-21 | -1.6500075E-22 |
| 22 | 0 | -1.0178406E-19 | 6.6321578E-05 | -4.0709571E-06 | -1.1562578E-07 | 2.0009005E-08 | -1.0882304E-10 | -5.2254807E-11 | 6.4933405E-13 | 8.9068377E-14 | -1.0312329E-15 | -9.4576542E-17 | 8.7025324E-19 | 5.5326716E-20 | -3.1679067E-22 | -1.3433918E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.04 | mm | 0.0202 | printed | Table 7 |
| f_2 | focal length | position 2 | 5.54 | mm | 0.0222 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
