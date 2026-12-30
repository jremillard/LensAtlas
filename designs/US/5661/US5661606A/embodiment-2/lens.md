# Zoom lens, 7 elements, 1 to 2.7733 mm, f/3.58 to 5.85

- lens: US5661606A/embodiment-2
- source: US5661606A
- example: Table 2, Second Embodiment in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.7733
- f_number: 3.58 to 5.85
- half_field_deg: 36.05 to 14.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with high zoom ratio and including two
lens units". It has 7 elements and 1 aspheric surface. The focal length is 1 to 2.7733 mm at f/3.58
to 5.85, with a half field of 36.05 to 14.05 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d15 | d16 |
|---|---|---|---|---|---|---|
| 1 | 1 | 3.58 | 36.05 | 1.3404 | 0.0511 | 1.4712 |
| 2 | 2.0243 | not given | not given | 0.3054 | 0.2612 | 2.1015 |
| 3 | 2.7733 | 5.85 | 14.05 | 0.0325 | 0.4149 | 2.5625 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.6074 | 0.0648 | 1.86994 / 39.8 | element 1 |
| 2 | 0.7646 | 0.1619 | air |  |
| 3 | 1.726 | 0.0648 | 1.77279 / 49.5 | element 2, asphere |
| 4 | 0.8736 | 0.1307 | air |  |
| 5 | 1.0055 | 0.1619 | 1.80458 / 25.5 | element 3 |
| 6 | 2.7768 | d6 | air |  |
| 7 | 0.8195 | 0.1215 | 1.58913 / 61.1 | element 4 |
| 8 | 3.9093 | 0.0405 | air |  |
| 9 | infinity | 0.0081 | air | stop |
| 10 | 0.7632 | 0.1336 | 1.61272 / 58.5 | element 5 |
| 11 | 9.461 | 0.0567 | air |  |
| 12 | -3.2276 | 0.2389 | 1.79504 / 28.6 | element 6 |
| 13 | 0.5282 | 0.0445 | air |  |
| 14 | 0.9144 | 0.1215 | 1.60342 / 38 | element 7 |
| 15 | -1.6342 | d15 | air |  |
| 16 | infinity | d16 | air | flare stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 1.3141E-01 | 3.0019E-01 | -5.4953E-01 | 1.4001E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 2, Second Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1.4712 | mm | 0.006 | printed | Table 2, Second Embodiment in text.md |
| f_2 | focal length | position 2 | 2.0243 | mm | 0.0081 | printed | Table 2, Second Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 2.1015 | mm | 0.0121458 | printed | Table 2, Second Embodiment in text.md |
| f_3 | focal length | position 3 | 2.7733 | mm | 0.0111 | printed | Table 2, Second Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 2.5625 | mm | 0.0166398 | printed | Table 2, Second Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: radius 4 is printed 0.6736 and taken as 0.8736. With it all three focal
  lengths and image distances are as printed.
- The lengths are printed for a wide-angle focal length of 1.
- The patent writes the asphere as (y²/R)/(1 + sqrt(1 - k y²/R²)), so its k is 1 + K. It prints k =
  0, which is K = -1 here. The light at the long end is then seven times as sharp on the axis as
  with K = 0.
- The table was read by an AI from the text of the patent and traced before it was taken.
