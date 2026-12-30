# Zoom lens, 10 elements, 23.589 to 48.8 mm, f/4.14 to 5.57

- lens: US5721642A/embodiment-6
- source: US5721642A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 23.589 to 48.8
- f_number: 4.14 to 5.57
- half_field_deg: 41.455 to 23.895
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 10 elements and 1 aspheric
surface. The focal length is 23.589 to 48.8 mm at f/4.14 to 5.57, with a half field of 41.455 to
23.895 degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image.

| position | focal length | object distance | F-number | half field (deg) | d8 | d11 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 25.5 | infinity | 4.14 | 41.455 | 30.72035 | 4.4886 | 46.96915 |
| 2 | 35 | infinity | 4.7 | 31.85 | 14.23426 | 12.19658 | 55.7361 |
| 3 | 48.8 | infinity | 5.57 | 23.895 | 0.97971 | 11.98281 | 69.20417 |
| 4 | 23.589 | 372.7916 | not given | not given | 34.91466 | 0.27629 | 46.97612 |
| 5 | 32.171 | 372.7848 | not given | not given | 18.27179 | 8.15905 | 55.73615 |
| 6 | 43.835 | 372.785 | not given | not given | 5.18155 | 7.78097 | 69.20425 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 208.6765 | 3 | 1.603 / 65.4 | element 1 |
| 2 | -623.7782 | 0.0548 | air |  |
| 3 | 210.5357 | 2.5 | 1.603 / 65.4 | element 2 |
| 4 | 19.9725 | 5.5 | air | asphere |
| 5 | 42.5624 | 1.2 | 1.79668 / 45.4 | element 3 |
| 6 | 20.4141 | 5.6 | air |  |
| 7 | 24.8382 | 4 | 1.73038 / 25.5 | element 4 |
| 8 | 53.0936 | d8 | air |  |
| 9 | 1084.4533 | 1.6 | 1.67025 / 57.5 | element 5 |
| 10 | -27.9749 | 0.7 | 1.79504 / 28.6 | element 6 |
| 11 | -45.7106 | d11 | air |  |
| 12 | infinity | 0.2 | air | stop |
| 13 | 16.7266 | 3.0018 | 1.65128 / 38.2 | element 7 |
| 14 | 41.3336 | 1.2876 | air |  |
| 15 | -45.91 | 6.1272 | 1.74 / 28.2 | element 8 |
| 16 | 22.3961 | 1.769 | air |  |
| 17 | 90.042 | 3.6026 | 1.51823 / 58.9 | element 9 |
| 18 | -21.8614 | 0.8623 | air |  |
| 19 | 457.3628 | 4.043 | 1.58144 / 40.8 | element 10 |
| 20 | -77.1791 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.0813 | -7.5E-06 | -1.0998E-08 | -9.0408E-12 | -1.6277E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.5 | mm | 0.102 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 48.8 | mm | 0.195 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The near positions: the patent prints the distance from the object to the image plane. The object
  distance from surface 1 is calculated from it. The traced image then falls on the same plane as at
  infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
