# Zoom lens, 7 elements, 1 to 2.49 mm, f/2.74 to 4.37

- lens: US6308011B1/example-15
- source: US6308011B1
- example: Numerical example 15, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.49
- f_number: 2.74 to 4.37
- half_field_deg: 36.555 to 16.555
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographic apparatus having
the same". It has 7 elements with 2 aspheric surfaces. The focal length is 1 to 2.49 mm at f/2.74 to
4.37, with a half field of 36.555 to 16.555 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/5
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.74 | 36.555 | 3.01 | 0.95 | 0.4246785 |
| 2 | 1.99 | not given | not given | 0.97 | 2.34 | 0.4972649 |
| 3 | 2.49 | 4.37 | 16.555 | 0.54 | 3.08 | 0.5446411 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.506 | 0.1977 | 1.7725 / 49.6 |  |
| 2 | 1.3592 | 0.692 | air |  |
| 3 | 6.2431 | 0.2966 | 1.6779 / 55.3 |  |
| 4 | 1.2032 | 0.2966 | air | asphere |
| 5 | 1.9771 | 0.4448 | 1.84666 / 23.8 |  |
| 6 | 4.9427 | d6 | air |  |
| 7 | infinity | 0.0989 | air | stop |
| 8 | 1.2376 | 0.519 | 1.834 / 37.2 |  |
| 9 | -5.0046 | 0.0321 | air |  |
| 10 | -2.4294 | 0.2471 | 1.80518 / 25.4 |  |
| 11 | 1.0998 | 0.0696 | air |  |
| 12 | 2.521 | 0.3707 | 1.6968 / 55.5 |  |
| 13 | -2.521 | d13 | air |  |
| 14 | 3.0472 | 0.3954 | 1.58313 / 59.4 | asphere |
| 15 | -24.7136 | 0.2471 | air |  |
| 16 | infinity | 0.865 | 1.51633 / 64.1 | filter or cover glass |
| 17 | infinity | d17 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -7.51656E-02 | -2.80215E-02 | 4.74401E-03 | -2.89948E-02 |
| 14 | 0 | -1.53234E-02 | 1.37043E-02 | -6.69772E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | lens table of numerical example 15 in text.md |
| f_2 | focal length | position 2 | 1.99 | mm | 0.00796 | printed | lens table of numerical example 15 in text.md |
| f_3 | focal length | position 3 | 2.49 | mm | 0.00996 | printed | lens table of numerical example 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
