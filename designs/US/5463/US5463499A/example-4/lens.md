# Zoom lens, 5 elements, 36.05 to 68 mm, f/4.5 to 8.5

- lens: US5463499A/example-4
- source: US5463499A
- example: Example 4 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.05 to 68
- f_number: 4.5 to 8.5
- half_field_deg: 30.5 to 17.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 5
elements and 5 aspheric surfaces. The focal length is 36.05 to 68 mm at f/4.5 to 8.5, with a half
field of 30.5 to 17.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d9 |
|---|---|---|---|---|---|
| 1 | 36.05 | 4.5 | 30.5 | 7.91 | 11.3 |
| 2 | 50 | 6.2 | 23.1 | 4.69 | 23.35 |
| 3 | 68 | 8.5 | 17.5 | 2.49 | 38.9 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.664 | 1.3 | 1.801 / 35 | element 1, asphere |
| 2 | 19.256 | 2 | 1.72916 / 54.7 | element 2 |
| 3 | 57.63 | 3.34 | air | asphere |
| 4 | 92.721 | 3 | 1.51728 / 69.6 | element 3, asphere |
| 5 | -11.731 | d5 | air |  |
| 6 | -29.116 | 2.5 | 1.58547 / 29.9 | element 4, asphere |
| 7 | -19.623 | 4.75 | air |  |
| 8 | -10 | 1.8 | 1.7725 / 49.6 | element 5 |
| 9 | -65.66 | d9 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -3.7335714E-04 | -2.3381363E-06 | 0 |
| 3 | 0 | -5.0000002E-04 | 7.8892879E-07 | 0 |
| 4 | 0 | -2.3135254E-04 | 2.5132805E-08 | 0 |
| 6 | 0 | 4.3305326E-05 | 1.0069011E-06 | 1.6350554E-09 |
| 9 | 0 | -2.777027E-05 | 7.8884771E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.05 | mm | 0.144 | printed | Example 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 11.3 | mm | 0.2163 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Example 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 23.35 | mm | 0.3 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | Example 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 38.9 | mm | 0.408 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
