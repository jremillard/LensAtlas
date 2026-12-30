# Zoom lens, 16 elements, 24.6 to 67.9 mm, f/4.12

- lens: US12724245B2/example-1
- source: US12724245B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 24.6 to 67.9
- f_number: 4.12
- half_field_deg: 41.33 to 17.67
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon from a patent on lenses with thin resin layers. It has 16 elements and 4
aspheric surfaces. The focal length is 24.6 to 67.9 mm at f/4.12, with a half field of 41.33 to
17.67 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d3 | d12 | d14 | d17 | d23 | d26 | d32 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.6 | 4.12 | 41.33 | infinity | 1.2 | 14.7183 | 4.429 | 2.928 | 1.6973 | 1.8567 | 20.95 |
| 2 | 35 | 4.12 | 31.72 | infinity | 6.2051 | 7.5639 | 4.6576 | 2.6994 | 1.9626 | 1.3851 | 29 |
| 3 | 67.9 | 4.12 | 17.67 | infinity | 19.6195 | 1 | 6.2219 | 1.1351 | 2.3469 | 0.5926 | 50.49 |
| 4 | not given | not given | not given | 190.0037 | 1.2 | 14.7183 | 2.13 | 5.2371 | 1.6973 | 1.8567 | 20.95 |
| 5 | not given | not given | not given | 184.3079 | 6.2051 | 7.5639 | 2.3769 | 5.0005 | 1.9626 | 1.3851 | 29 |
| 6 | not given | not given | not given | 156.3736 | 19.6195 | 1 | 3.5021 | 4.0747 | 2.3469 | 0.5926 | 50.49 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.5582 | 1.2 | 1.92286 / 20.88 | element 1 |
| 2 | 58.8628 | 8 | 1.7725 / 49.6 | element 2 |
| 3 | -807.8867 | d3 | air |  |
| 4 | 46.3012 | 0.12 | 1.57844 / 32.31 | resin, asphere |
| 5 | 48.5957 | 1 | 1.6134 / 44.27 | element 3 |
| 6 | 15.6877 | 7.54 | air |  |
| 7 | -49.7225 | 0.8 | 1.6516 / 58.54 | element 4 |
| 8 | 26.1985 | 0.3 | air |  |
| 9 | 25.3957 | 4.3 | 1.85478 / 24.8 | element 5 |
| 10 | -162.7544 | 1.35 | air |  |
| 11 | -35.0984 | 0.8 | 1.7725 / 49.6 | element 6 |
| 12 | -264.6203 | d12 | air |  |
| 13 | 34.4152 | 3.75 | 1.62041 / 60.29 | element 7 |
| 14 | -47.7999 | d14 | air |  |
| 15 | -28.2385 | 0.1 | 1.58946 / 30.62 | resin, asphere |
| 16 | -28.1648 | 0.8 | 1.7725 / 49.6 | element 8 |
| 17 | 85.368 | d17 | air |  |
| 18 | infinity | 0.3 | air |  |
| 19 | 21.6525 | 6.3 | 1.497 / 81.54 | element 9 |
| 20 | -41.4868 | 0.8 | 1.85478 / 24.8 | element 10 |
| 21 | -73.4806 | 0.3 | air |  |
| 22 | 20.8538 | 5.9 | 1.497 / 81.54 | element 11 |
| 23 | -57.2878 | d23 | air |  |
| 24 | -32.8448 | 2.5 | 1.92286 / 20.88 | element 12 |
| 25 | -24.6748 | 0.8 | 1.77047 / 29.74 | element 13 |
| 26 | 520.036 | d26 | air |  |
| 27 | 21.744 | 2.75 | 1.7859 / 44.2 | element 14 |
| 28 | 44.4433 | 1.9 | air |  |
| 29 | 60.3557 | 1.2 | 1.804 / 46.58 | element 15, asphere |
| 30 | 50.2598 | 6.7137 | air | asphere |
| 31 | -14.0878 | 1.2 | 1.552 / 70.7 | element 16 |
| 32 | -21.4012 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | -1.2241E-06 | -1.69358E-09 | -5.41969E-11 | 1.88636E-13 | -3.12307E-16 |
| 15 | 0 | 1.32862E-06 | 1.95072E-09 | -4.31354E-11 | 5.25362E-13 | -7.48925E-15 |
| 29 | 0 | -5.4496E-05 | -7.47516E-08 | 1.76609E-09 | -8.16025E-12 | 0 |
| 30 | 0 | -5.26123E-07 | -4.71521E-09 | 1.67048E-09 | -7.0137E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.6 | mm | 0.0984 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens table prints 20.4643, 28.5451 and 49.9385 mm as the last space. The light comes together
  at the printed back focus of 20.95, 29.00, 50.49 mm, and the printed overall length also needs
  that value. It is used here.
- Positions 4 to 6 are the settings for a near object at the three zoom positions. Their focal
  lengths are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
