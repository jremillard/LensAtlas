# Zoom lens, 6 elements, 39.6 to 120.08 mm, f/3.9 to 11.8

- lens: US6404562B1/example-7
- source: US6404562B1
- example: Example 7 (tables 16 and 17) in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.6 to 120.08
- f_number: 3.9 to 11.8
- half_field_deg: 28 to 10
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 6 elements and 5 aspheric
surfaces. The focal length is 39.6 to 120.08 mm at f/3.9 to 11.8, with a half field of 28 to 10
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.8 behind surface 8, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 39.6 | 3.9 | 28 | 16.74 | 8.19 |
| 2 | 66.3 | not given | not given | 8.62 | 33.46102 |
| 3 | 120.08 | 11.8 | 10 | 3.23 | 84.38 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 478.411 | 2.5 | 1.525 / 56 | element 1, asphere |
| 2 | -80.267 | 0.9 | air |  |
| 3 | -25.519 | 1.6 | 1.583 / 30 | element 2 |
| 4 | 196.566 | 4.5 | air | asphere |
| 5 | 32.633 | 3.5 | 1.50137 / 56.4 | element 3 |
| 6 | -32.288 | 0.5 | air |  |
| 7 | -86.372 | 2.5 | 1.525 / 56 | element 4 |
| 8 | -22.085 | d8 | air | asphere |
| 9 | -82.716 | 2.2 | 1.525 / 56 | element 5, asphere |
| 10 | -84.163 | 6.51 | air | asphere |
| 11 | -10.995 | 1.5 | 1.6968 / 55.5 | element 6 |
| 12 | -26.869 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -4.8016E-05 | -2.5221E-07 | 4.3574E-09 | -3.9193E-11 |
| 4 | 0 | -1.8686E-05 | 4.2045E-08 | 6.2129E-09 | -9.434E-11 |
| 8 | -3.3423 | -1.7355E-05 | 3.2906E-07 | -8.9883E-09 | 8.9295E-11 |
| 9 | 69.958 | 1.3193E-04 | 1.1462E-06 | -1.2949E-08 | 1.2449E-10 |
| 10 | -399.41 | -1.0776E-05 | 2.3752E-06 | -2.8387E-08 | 1.8777E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.6 | mm | 0.158 | printed | Example 7 (tables 16 and 17) in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.19 | mm | 0.05 | printed | Example 7 (tables 16 and 17) in text.md |
| f_2 | focal length | position 2 | 66.3 | mm | 0.265 | printed | Example 7 (tables 16 and 17) in text.md |
| f_3 | focal length | position 3 | 120.08 | mm | 0.48 | printed | Example 7 (tables 16 and 17) in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 84.38 | mm | 0.05 | printed | Example 7 (tables 16 and 17) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints K = -3.3423 x 10^1 for surface 8. It is -3.3423: with it the light on the axis
  is sharp to 0.02 mm and the oblique light too at all three positions, as printed the light spreads
  over many millimeters.
- The patent says that the diaphragm stands 0.8 mm behind the sixth surface and calls the variable
  space d6. Both belong to surface 8, as the table shows; example 8 has the same place.
- Lenses 1, 2, 4 and 5 are plastic.
- The table was read by an AI from the text of the patent and traced before it was taken.
