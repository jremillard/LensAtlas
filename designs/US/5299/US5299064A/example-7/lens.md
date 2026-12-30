# Zoom lens, 11 elements, 1 to 7.54 mm, f/2.05 to 2.88

- lens: US5299064A/example-7
- source: US5299064A
- example: Example 7 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.54
- f_number: 2.05 to 2.88
- half_field_deg: 27.9 to 4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 11
elements and 3 aspheric surfaces. The focal length is 1 to 7.54 mm at f/2.05 to 2.88, with a half
field of 27.9 to 4 degrees. The table gives 3 positions.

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
| 1 | 1 | 2.05 | 27.9 | 0.19 | 2.18 | 0.76 | 0.43 | 0.223027 |
| 2 | 2.94 | not given | not given | 1.39 | 0.98 | 0.39 | 0.8 | 0.2135717 |
| 3 | 7.54 | 2.88 | 4 | 2.1 | 0.27 | 0.85 | 0.33 | 0.2194686 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.869 | 0.1488 | 1.80518 / 25.4 | element 1 |
| 2 | 2.81 | 0.6364 | 1.51633 / 64.2 | element 2 |
| 3 | -9.2781 | 0.0331 | air |  |
| 4 | 2.565 | 0.4298 | 1.804 / 46.6 | element 3 |
| 5 | 11.1441 | d5 | air |  |
| 6 | -18.9651 | 0.0826 | 1.883 / 40.8 | element 4 |
| 7 | 0.8429 | 0.3192 | air |  |
| 8 | -1.472 | 0.0826 | 1.51742 / 52.4 | element 5 |
| 9 | 1.1074 | 0.2893 | 1.84666 / 23.8 | element 6 |
| 10 | 17.5299 | d10 | air |  |
| 11 | infinity | 0.17 | air | stop |
| 12 | 1.3497 | 0.4793 | 1.58913 / 61.2 | element 7, asphere |
| 13 | -106.56 | d13 | air |  |
| 14 | 1.5714 | 0.0826 | 1.84666 / 23.8 | element 8 |
| 15 | 0.8573 | 0.0264 | air |  |
| 16 | 0.9262 | 0.5455 | 1.58913 / 61.2 | element 9 |
| 17 | -3.56258 | d17 | air | asphere |
| 18 | -5.1552 | 0.0992 | 1.8061 / 33.3 | element 10 |
| 19 | 6.52315 | 0.4959 | air | asphere |
| 20 | infinity | 0.876 | 1.51633 / 64.2 | element 11 |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -5.42644E-02 | -1.09067E-02 | -1.08029E-02 |
| 17 | 0 | 3.69499E-02 | -4.11997E-02 | -1.89899E-01 |
| 19 | 0 | 5.08881E-03 | 3.56197E-01 | -7.07432E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.02 | printed | Example 7 in text.md |
| f_2 | focal length | position 2 | 2.94 | mm | 0.02 | printed | Example 7 in text.md |
| f_3 | focal length | position 3 | 7.54 | mm | 0.02 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
