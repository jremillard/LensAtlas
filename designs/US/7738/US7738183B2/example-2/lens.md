# Zoom lens, 7 elements, 4.69 to 21.6 mm, f/2.64 to 5.97

- lens: US7738183B2/example-2
- source: US7738183B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.69 to 21.6
- f_number: 2.64 to 5.97
- half_field_deg: 32.76 to 7.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 7 elements and 2 aspheric surfaces. The focal length is 4.69 to 21.6 mm at f/2.64
to 5.97, with a half field of 32.76 to 7.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.69 | 2.63625 | 32.7568 | 23.7997 | 3.56156 | 4.28378 | 0.501431 |
| 2 | 12.63504 | 4.15897 | 13.3905 | 5.9302 | 13.08414 | 3.81077 | 0.510711 |
| 3 | 21.6 | 5.97401 | 7.9527 | 1.86773 | 23.53292 | 2.41208 | 0.530874 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.755 | 1.8 | 1.882997 / 40.8 | element 1 |
| 2 | 6.1 | 3.21 | air | asphere |
| 3 | 10.149 | 1.75 | 1.92286 / 18.9 | element 2 |
| 4 | 14.786 | d4 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 8.357 | 1.5 | 1.48749 / 70.2 | element 3 |
| 7 | 46.396 | 0.1 | air |  |
| 8 | 6.844 | 2.5 | 1.83 / 59 | element 4, asphere |
| 9 | -15.99 | 0.15 | air |  |
| 10 | -11.679 | 1.05 | 1.834 / 37.2 | element 5 |
| 11 | 4.846 | 0.7 | air |  |
| 12 | 29.45 | 1.3 | 1.83 / 59 | element 6 |
| 13 | -24.852 | d13 | air |  |
| 14 | 18.994 | 1.2 | 1.83 / 59 | element 7 |
| 15 | 1030.417 | d15 | air |  |
| 16 | infinity | 1 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.18448 | 8.84631E-04 | -2.99072E-06 | -7.3568E-10 | 8.07336E-10 |
| 8 | 0.41329 | -2.07296E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.69 | mm | 0.0188 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.44327 | mm | 0.0218 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 12.63504 | mm | 0.0505 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.97026 | mm | 0.0199 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 21.6 | mm | 0.0864 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.57156 | mm | 0.0143 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: d15 at position 1 is 4.28378, the patent text has 4.82378 (two digits
  exchanged). With 4.28378 the spaces add up to the printed back focus (5.44327) and the image plane
  is 0.5 mm behind the plate as at the other positions.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 3.60244). The
  printed number is the sum of the printed spaces; the paraxial focus of a ray tracer lies 0.03 mm
  behind that plane.
