# Zoom lens, 15 elements, 1 to 19.87 mm, f/1.65 to 3.69

- lens: US5847882A/example-13
- source: US5847882A
- example: Example 13 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 19.87
- f_number: 1.65 to 3.69
- half_field_deg: 31.05 to 1.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focusing zoom lens". It has 15 elements
and 1 aspheric surface. The focal length is 1 to 19.87 mm at f/1.65 to 3.69, with a half field of
31.05 to 1.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d21 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 31.05 | 0.22 | 6.68 | 0.53 | 2.54 | 1.017897 |
| 2 | 8.03 | not given | not given | 5.2 | 1.7 | 2.34 | 0.73 | 1.020256 |
| 3 | 19.87 | 3.69 | 1.75 | 6.61 | 0.29 | 0.38 | 2.69 | 1.01305 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.16 | 0.29 | 1.846659 / 23.8 | element 1 |
| 2 | 7.259 | 0.17 | air |  |
| 3 | 10.317 | 0.71 | 1.603112 / 60.7 | element 2 |
| 4 | -67.467 | 0.05 | air |  |
| 5 | 5.595 | 0.91 | 1.603112 / 60.7 | element 3 |
| 6 | 59.378 | d6 | air |  |
| 7 | 12.01 | 0.15 | 1.882997 / 40.8 | element 4 |
| 8 | 1.485 | 0.53 | air |  |
| 9 | -2.113 | 0.15 | 1.804 / 46.6 | element 5 |
| 10 | 6.321 | 0.21 | air |  |
| 11 | 5.644 | 0.44 | 1.846659 / 23.8 | element 6 |
| 12 | -5.644 | d12 | air |  |
| 13 | infinity | 0.32 | air | stop |
| 14 | 24.83 | 0.64 | 1.719995 / 50.3 | element 7 |
| 15 | -5.022 | 0.05 | air |  |
| 16 | 6.669 | 1.18 | 1.719995 / 50.3 | element 8 |
| 17 | -2.456 | 0.17 | 1.846659 / 23.8 | element 9 |
| 18 | -9.449 | d18 | air |  |
| 19 | -3.27 | 0.49 | 1.846659 / 23.8 | element 10 |
| 20 | -2.059 | 0.17 | 1.603112 / 60.7 | element 11 |
| 21 | 5.7 | d21 | air |  |
| 22 | 9.12 | 0.74 | 1.583126 / 59.4 | element 12 |
| 23 | -3.899 | 0.05 | air | asphere |
| 24 | 2.953 | 0.15 | 1.846659 / 23.8 | element 13 |
| 25 | 1.507 | 0.02 | air |  |
| 26 | 1.544 | 0.98 | 1.518229 / 59 | element 14 |
| 27 | 26.939 | 0.49 | air |  |
| 28 | infinity | 1.07 | 1.51633 / 64.2 | face plate or filter, element 15 |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | -0.471958 | -6.66698E-05 | 1.53449E-04 | 7.2436E-05 | -5.52728E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 13 in text.md |
| f_2 | focal length | position 2 | 8.03 | mm | 0.0321 | printed | Example 13 in text.md |
| f_3 | focal length | position 3 | 19.87 | mm | 0.0795 | printed | Example 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 21 is printed as 9.120, the same number as radius 22. With it the focal lengths are 9 %
  off. The value 5.70 used here is calculated: with it the fourth lens group has its printed focal
  length of -4.05 and all focal lengths follow within 0.25 %.
- K of surface 23 is printed as "-4.71958-01" and read as -4.71958e-01.
- The patent gives all lengths relative to the shortest focal length.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.00079 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
