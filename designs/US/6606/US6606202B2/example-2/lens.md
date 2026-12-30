# Zoom lens, 13 elements, 4.31 to 42.08 mm, f/1.65 to 2.88

- lens: US6606202B2/example-2
- source: US6606202B2
- example: Example 2 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4.31 to 42.08
- f_number: 1.65 to 2.88
- half_field_deg: 24.3 to 3.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and optical apparatus using
the same". It has 13 elements and 2 aspheric surfaces. The focal length is 4.31 to 42.08 mm at
f/1.65 to 2.88, with a half field of 24.3 to 3.1 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d19 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.31 | 1.65 | 24.3 | 0.87 | 20.58 | 3.39 | 3.45 | 1.793645 |
| 2 | 5.32 | not given | not given | 3.74 | 17.71 | 2.87 | 3.97 | 1.792267 |
| 3 | 17.82 | not given | not given | 15.22 | 6.22 | 1.11 | 5.73 | 1.795484 |
| 4 | 42.08 | 2.88 | 3.1 | 20.01 | 1.44 | 4.01 | 2.84 | 1.776616 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.469 | 1.4 | 1.84666 / 23.9 | element 1 |
| 2 | 24.226 | 7.19 | 1.48749 / 70.2 | element 2 |
| 3 | -211.816 | 0.2 | air |  |
| 4 | 21.693 | 3.76 | 1.7725 / 49.6 | element 3 |
| 5 | 67.659 | d5 | air |  |
| 6 | 92.075 | 0.6 | 1.834 / 37.2 | element 4 |
| 7 | 5.742 | 2.33 | air |  |
| 8 | -16.244 | 0.5 | 1.883 / 40.8 | element 5 |
| 9 | 34.235 | 0.57 | air |  |
| 10 | 14.795 | 2.02 | 1.84666 / 23.9 | element 6 |
| 11 | -20.997 | 0.5 | 1.48749 / 70.2 | element 7 |
| 12 | 59.229 | d12 | air |  |
| 13 | infinity | 3.3 | air | stop |
| 14 | 12.258 | 2.01 | 1.8061 / 40.7 | element 8, asphere |
| 15 | 147.057 | 3.41 | air |  |
| 16 | 19.465 | 0.5 | 1.84666 / 23.9 | element 9 |
| 17 | 6.946 | 2.79 | 1.48749 / 70.2 | element 10 |
| 18 | -111.838 | 1.22 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 13.361 | 2.45 | 1.7433 / 49.3 | element 11, asphere |
| 21 | -16.742 | 0.5 | 1.84666 / 23.9 | element 12 |
| 22 | -118.449 | d22 | air |  |
| 23 | infinity | 3.6 | 1.51633 / 64.1 | element 13 |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -1.6008 | 6.4435E-05 | -1.6747E-06 | 8.1563E-08 | -1.3535E-09 |
| 20 | 1.9847 | -1.4203E-04 | -3.8896E-08 | -3.3482E-09 | -9.6537E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.31 | mm | 0.0172 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 5.32 | mm | 0.0213 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 17.82 | mm | 0.0713 | printed | Example 2 in text.md |
| f_4 | focal length | position 4 | 42.08 | mm | 0.168 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
