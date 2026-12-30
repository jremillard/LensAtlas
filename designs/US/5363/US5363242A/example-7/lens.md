# Zoom lens, 9 elements, 1 to 7.6 mm, f/1.85 to 2.65

- lens: US5363242A/example-7
- source: US5363242A
- example: Example 7 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 7.6
- f_number: 1.85 to 2.65
- half_field_deg: 27 to 3.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 9
elements and 5 aspheric surfaces. The focal length is 1 to 7.6 mm at f/1.85 to 2.65, with a half
field of 27 to 3.85 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d12 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 27 | 0.36 | 2.48 | 1.04 | 1.109668 |
| 2 | 7.6 | 2.65 | 3.85 | 2.65 | 0.19 | 1.04 | 1.113233 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.113 | 0.1562 | 1.78472 / 25.7 | element 1 |
| 2 | 3.075 | 0.2139 | air |  |
| 3 | 2.318 | 1.0905 | 1.603 / 65.5 | element 2, asphere |
| 4 | -8.43 | d4 | air | asphere |
| 5 | -23.904 | 0.125 | 1.883 / 40.8 | element 3 |
| 6 | 0.768 | 0.3658 | air | asphere |
| 7 | -1.376 | 0.125 | 1.64328 / 47.8 | element 4 |
| 8 | 1.119 | 0.2917 | 1.85026 / 32.3 | element 5 |
| 9 | -2.955 | d9 | air |  |
| 10 | infinity | 0.2188 | air | stop |
| 11 | 4.188 | 0.5 | 1.58313 / 59.4 | element 6, asphere |
| 12 | -4.392 | d12 | air |  |
| 13 | 2.446 | 0.1458 | 1.84666 / 23.9 | element 7 |
| 14 | 1.26 | 0.0149 | air |  |
| 15 | 1.35 | 0.875 | 1.58313 / 59.4 | element 8 |
| 16 | -3.104 | 0.8333 | air | asphere |
| 17 | infinity | 0.8333 | 1.51633 / 64.2 | element 9 |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -5.854E-03 | -8.739E-04 | 0 |
| 4 | 0 | 1.689E-03 | 6.565E-04 | 0 |
| 6 | 0 | -6.789E-02 | 0 | 0 |
| 11 | 0 | -1.586E-02 | 1.011E-02 | -1.198E-02 |
| 16 | 0 | -7.281E-03 | 4.308E-03 | -3.633E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 7 in text.md |
| f_2 | focal length | position 2 | 7.6 | mm | 0.0304 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
