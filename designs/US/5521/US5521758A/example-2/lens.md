# Zoom lens with image stabilization, 10 elements, 1 to 7.6 mm

- lens: US5521758A/example-2
- source: US5521758A
- example: Example 2 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.6
- f_number: 2.05 to 2.882
- half_field_deg: 24 to 3.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Variable-magnification optical system capable
of image stabilization". It has 10 elements and 3 aspheric surfaces. The focal length is 1 to 7.6 mm
at f/2.05 to 2.882, with a half field of 24 to 3.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.05 | 24 | 0.09 | 2.47 | 0.99 | 0.6275005 |
| 2 | 1.8 | not given | not given | 0.95 | 1.6 | 0.59 | 1.030659 |
| 3 | 7.6 | 2.882 | 3.3 | 2.42 | 0.13 | 0.98 | 0.6456448 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2083 | 1.51633 / 64.2 | element 1 |
| 2 | infinity | 0.28 | air | asphere |
| 3 | 8.6537 | 0.1528 | 1.80518 / 25.4 | element 2 |
| 4 | 2.6736 | 0.6945 | 1.62299 / 58.2 | element 3 |
| 5 | -50.9433 | 0.0278 | air |  |
| 6 | 2.9458 | 0.4167 | 1.8061 / 41 | element 4 |
| 7 | 9.7227 | 0.22 | air |  |
| 8 | infinity | d8 | air |  |
| 9 | 29.9682 | 0.0694 | 1.883 / 40.8 | element 5 |
| 10 | 0.8233 | 0.3123 | air |  |
| 11 | -0.9646 | 0.0694 | 1.58144 / 40.8 | element 6 |
| 12 | 1.3462 | 0.2778 | 1.84666 / 23.8 | element 7 |
| 13 | -2.5971 | d13 | air |  |
| 14 | infinity | 0.1667 | air | stop |
| 15 | 1.8533 | 0.4167 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -11.4523 | d16 | air |  |
| 17 | 2.8775 | 0.0694 | 1.84666 / 23.8 | element 9 |
| 18 | 1.1272 | 0.0347 | air |  |
| 19 | 1.2844 | 0.5278 | 1.58313 / 59.4 | element 10 |
| 20 | -2.3519 | 1.1112 | air | asphere |
| 21 | infinity | 0.7778 | 1.51633 / 64.2 | plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -5.59792E-04 | 0 | 0 |
| 15 | -0.0787402 | -2.81506E-02 | -2.77357E-02 | 1.40493E-02 |
| 20 | 0 | 5.22976E-04 | -5.07458E-02 | -2.86992E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 1.8 | mm | 0.0072 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 7.6 | mm | 0.0304 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are given for a shortest focal length of 1.
- This lens can shift its picture against camera shake: one part of the first lens unit is tilted.
  The table is for the untilted lens.
- The first zoom value of D13 is printed as 2.74. Used here: 2.47. The sum of D8 and D13 is then
  2.55 to 2.56 at all positions, and the focal length is 1; with 2.74 it is 0.925.
- The table was read by an AI from the text of the patent and traced before it was taken.
