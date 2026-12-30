# Zoom lens with an aspheric front lens, 36 to 68 mm, embodiment 2

- lens: US5321553A/embodiment-2
- source: US5321553A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 3.3 to 4.5
- half_field_deg: 31.3 to 17.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for single-lens reflex cameras, by Nikon. The concave side of the front negative lens is
an asphere that needs only a cone constant and small corrections.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d18 | d19 |
|---|---|---|---|---|---|---|
| 1 | 36 | 3.3 | 31.3 | 48.091 | 40.213 | 43.186216 |
| 2 | 51.6 | not given | not given | 25.417 | 51.913 | 54.884775 |
| 3 | 68 | 4.5 | 17.6 | 12.798 | 64.213 | 67.181911 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 230.342 | 7 | 1.69895 / 30.04 | element 1 |
| 2 | -202.742 | 1.5 | air |  |
| 3 | -194.411 | 1.493 | 1.7481 / 52.3 | element 2 |
| 4 | 37.731 | d4 | air | asphere |
| 5 | 59.25 | 1.2 | 1.7409 / 52.3 | element 3 |
| 6 | 32.104 | 3.6 | air |  |
| 7 | 31.99 | 7 | 1.62041 / 60.14 | element 4 |
| 8 | -66.819 | 0.5 | air |  |
| 9 | 22.986 | 5 | 1.62041 / 60.14 | element 5 |
| 10 | -54.14 | 1.2 | 1.744 / 45 | element 6 |
| 11 | 47.588 | 10.048 | air |  |
| 12 | -50.947 | 1.5 | 1.7495 / 35.19 | element 7 |
| 13 | 26.694 | 4 | air |  |
| 14 | -151.83 | 2 | 1.79504 / 28.57 | element 8 |
| 15 | -35 | 1 | 1.80411 / 46.55 | element 9 |
| 16 | -41.303 | 0.2 | air |  |
| 17 | 99.411 | 4.5 | 1.77279 / 49.45 | element 10 |
| 18 | -14.213 | 1.7 | 1.72342 / 37.9 | element 11 |
| 19 | -133.381 | d19 | air |  |

Materials are index / Abbe number.

| surface | K | A6 | A10 |
|---|---|---|---|
| 4 | -0.55 | 8.078E-10 | 6E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | table |
| f_2 | focal length | position 2 | 51.6 | mm | 0.206 | printed | table |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 9 is printed as 22.906 and taken as 22.986. As printed,
  the focal lengths are 35.80, 51.26 and 67.49. With this change they are 36.00, 51.60 and 67.99,
  and the two groups get the round focal lengths -60.00 and 45.00.
- The patent prints the image distances 40.213, 51.913 and 64.213. The table gives 2.97 mm more in
  all three positions. This is not explained. The patent also calls this space d18, although the
  lens has 19 surfaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
