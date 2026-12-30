# Zoom lens, 9 elements, 1 to 3 mm, f/2.5 to 4.5

- lens: US6744564B2/example-4
- source: US6744564B2
- example: Example 4 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3
- f_number: 2.5 to 4.5
- half_field_deg: 30.79 to 10.79
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 9 elements and 2 aspheric surfaces. The focal length is 1 to 3 mm at f/2.5 to 4.5,
with a half field of 30.79 to 10.79 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.5 | 30.79 | 2.7 | 0.42 | 0.81 | -0.01668822 |
| 2 | 1.733 | 3.31 | 18.5 | 1.28 | 1.76 | 0.46 | -0.02992625 |
| 3 | 3 | 4.5 | 10.79 | 0.29 | 3.27 | 0.31 | -0.04646212 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.732 | 0.14 | 1.79952 / 42.22 | element 1 |
| 2 | 1.591 | 0.14 | air |  |
| 3 | 2.927 | 0.22 | 1.8061 / 40.92 | element 2, asphere |
| 4 | 1.218 | 0.23 | air |  |
| 5 | 1.615 | 0.38 | 1.84666 / 23.78 | element 3 |
| 6 | 4.774 | d6 | air |  |
| 7 | infinity | 0.14 | air | stop |
| 8 | 0.932 | 0.48 | 1.8061 / 40.92 | element 4, asphere |
| 9 | 7.556 | 0.14 | 1.84666 / 23.78 | element 5 |
| 10 | 0.824 | 0.18 | air |  |
| 11 | 3.445 | 0.24 | 1.72916 / 54.68 | element 6 |
| 12 | -2.68 | d12 | air |  |
| 13 | 5.006 | 0.31 | 1.58913 / 61.14 | element 7 |
| 14 | -7.258 | d14 | air |  |
| 15 | infinity | 0.25 | 1.54771 / 62.84 | element 8 |
| 16 | infinity | 0.14 | air |  |
| 17 | infinity | 0.14 | 1.51633 / 64.14 | element 9 |
| 18 | infinity | 0.17 | air |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.85367E-02 | 1.14007E-02 | -6.8867E-04 | 5.90038E-03 |
| 8 | 0 | -6.72801E-02 | -4.58387E-02 | -7.4105E-02 | -2.20526E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 1.733 | mm | 0.00693 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 3 | mm | 0.012 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is given for a focal length of 1 mm at the wide end; it prints lengths with two or three
  decimals only.
- The text also prints spaces for a near object without its distance; they are not given here.
- The table was read by an AI from the text of the patent and traced before it was taken.
