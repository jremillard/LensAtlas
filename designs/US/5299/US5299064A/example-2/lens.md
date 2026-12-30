# Zoom lens, 11 elements, 1 to 7.59 mm, f/2.05 to 2.88

- lens: US5299064A/example-2
- source: US5299064A
- example: Example 2 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.59
- f_number: 2.05 to 2.88
- half_field_deg: 26.2 to 3.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 11
elements and 3 aspheric surfaces. The focal length is 1 to 7.59 mm at f/2.05 to 2.88, with a half
field of 26.2 to 3.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.05 | 26.2 | 0.14 | 2.25 | 0.74 | 0.55 | 0.2450318 |
| 2 | 3.04 | not given | not given | 1.44 | 0.94 | 0.31 | 0.98 | 0.2537274 |
| 3 | 7.59 | 2.88 | 3.7 | 2.21 | 0.18 | 0.71 | 0.58 | 0.2271339 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.1978 | 0.1382 | 1.80518 / 25.4 | element 1 |
| 2 | 2.573 | 0.553 | 1.51633 / 64.1 | element 2 |
| 3 | -25.9102 | 0.023 | air |  |
| 4 | 2.8372 | 0.4147 | 1.804 / 46.6 | element 3 |
| 5 | 23.1073 | d5 | air |  |
| 6 | -13.7908 | 0.0768 | 1.883 / 40.8 | element 4 |
| 7 | 0.8774 | 0.2611 | air |  |
| 8 | -1.2666 | 0.0768 | 1.51823 / 59 | element 5 |
| 9 | 1.1383 | 0.2688 | 1.80518 / 25.4 | element 6 |
| 10 | -13.6177 | d10 | air |  |
| 11 | infinity | 0.15 | air | stop |
| 12 | 1.2741 | 0.4762 | 1.51633 / 64.1 | element 7, asphere |
| 13 | -19.129 | d13 | air |  |
| 14 | 1.7709 | 0.0922 | 1.84666 / 23.8 | element 8 |
| 15 | 0.9293 | 0.023 | air |  |
| 16 | 1.0077 | 0.4608 | 1.6228 / 57.1 | element 9 |
| 17 | -4.0116 | d17 | air | asphere |
| 18 | 8.3832 | 0.0768 | 1.76182 / 26.5 | element 10 |
| 19 | 1.9874 | 0.4608 | air | asphere |
| 20 | infinity | 0.8602 | 1.51633 / 64.1 | element 11 |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -6.7762E-02 | -1.8094E-02 | -1.4784E-02 |
| 17 | 0 | 3.3926E-02 | -1.6544E-02 | -1.3663E-01 |
| 19 | 0 | 4.8186E-02 | 4.7864E-01 | -9.3176E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.02 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 3.04 | mm | 0.02 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 7.59 | mm | 0.02 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
